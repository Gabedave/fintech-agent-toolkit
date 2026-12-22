"""Guard the delivery paths that must actually load the authoring contract."""
from pathlib import Path
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "foundation/plugin/skills"
ROUTER = SKILLS / "{{ROUTER}}"


class AuthoringContract(unittest.TestCase):
    def test_draft_precedes_independent_review_and_host_readback_follows_push(self):
        playbook = (ROUTER / "references/playbooks/pull-request-preparation.md").read_text()
        draft = playbook.index("../pr-authoring.md")
        review = playbook.index("Invoke `$pre-push-review`")
        publish = playbook.index("Push and open")
        readback = playbook.index("../pr-authoring.md#hosted-readback")
        self.assertLess(draft, review)
        self.assertLess(review, publish)
        self.assertLess(publish, readback)

    def test_review_and_followthrough_share_the_authoring_record(self):
        for path, anchor in (
            (ROUTER / "SKILL.md", "criterion-record"),
            (SKILLS / "pre-push-review/SKILL.md", "independent-review"),
            (SKILLS / "ci-babysit/SKILL.md", "hosted-readback"),
        ):
            with self.subTest(path=path):
                self.assertIn("pr-authoring.md#" + anchor, path.read_text())
                contract = (ROUTER / "references/pr-authoring.md").read_text()
                self.assertIn("## " + anchor.replace("-", " "), contract.lower())

    def test_ui_requires_distinct_runtime_boundaries_and_fresh_captures(self):
        ui = (ROUTER / "references/ui-verification.md").read_text()
        for label in ("Component test", "Runtime harness", "Application journey",
                      "Integrated journey", "superseded"):
            self.assertIn(label, ui)

    def test_routing_checks_the_dependency_between_permissions_and_review(self):
        router = (ROUTER / "SKILL.md").read_text()
        for rule in ("upstream permissions", "progress to the requester",
                     "resource obligations are empty", "local implementation"):
            self.assertIn(rule, router)

    def test_transfer_receipts_and_hosted_verification_are_separate(self):
        ui = (ROUTER / "references/ui-verification.md").read_text()
        self.assertIn("upload receipt", ui)
        self.assertIn("blocked takes precedence", ui)

    def test_high_risk_record_checks_before_handoff(self):
        audit = (SKILLS / "pre-push-review/references/high-risk-audit.md").read_text()
        for rule in ("exit status", "first changed line", "verbatim", "pending",
                     "command budget", "standalone review"):
            self.assertIn(rule, audit)

    def test_direct_entry_playbooks_define_overloaded_terms_at_point_of_use(self):
        policies = (
            (SKILLS / "ci-babysit/SKILL.md", "recipient", "team-message"),
            (ROUTER / "references/playbooks/ci-failure.md",
             "decision-records.md#classification-precedence", "unknown scope"),
            (ROUTER / "references/playbooks/verification-maintenance.md",
             "implementation-readiness.md#resource-lifecycle", "repository-proof"),
        )
        for path, link_or_term, rule in policies:
            with self.subTest(path=path):
                body = path.read_text()
                self.assertIn(link_or_term, body)
                self.assertIn(rule, body)
