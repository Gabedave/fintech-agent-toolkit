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

    def test_plan_distinct_observations_before_spending_the_command_budget(self):
        review = SKILLS / "pre-push-review"
        entry = (review / "SKILL.md").read_text().split("## Scope and snapshot")[0]
        self.assertIn("required `references/` and small permitted source files together", entry)
        self.assertIn("ID check, baseline and distinct probes", entry)
        audit = (review / "references/high-risk-audit.md").read_text()
        self.assertIn("independent cause", audit)
        self.assertIn("report the gap", audit)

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


class ImmutableReviewIdentity(unittest.TestCase):
    def check_copy(self, *values):
        import subprocess
        import sys

        script = SKILLS / "pre-push-review/scripts/check_review_identity.py"
        self.assertTrue(script.is_file())
        return subprocess.run(
            [sys.executable, "-I", "-B", str(script), *values],
            capture_output=True, text=True, check=False,
        )

    def test_exact_copy_preserves_both_fields(self):
        import json

        for source in ("sha256:" + "aB123456" * 8, "abcd" * 10):
            with self.subTest(source=source):
                result = self.check_copy(source, source)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), {
                    "candidate_snapshot": source, "final_snapshot": source,
                })

    def test_incomplete_or_inconsistent_input_yields_no_identity(self):
        source = "sha256:" + "01234567" * 8
        for values in ((source,), (source[:-1], source[:-1]),
                       (source, source.replace("12", "21", 1)),
                       (source, source[7:]), ("bad", "bad")):
            with self.subTest(values=values):
                result = self.check_copy(*values)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(source, result.stderr)
                self.assertEqual(result.stdout, "")

    def test_independent_groups_preserve_order_and_width(self):
        blocks = ["ab1338ef", "fed9741a", "97ee4210", "581ce809", "fea743ab",
                  "acf71035", "1133579a", "cd479ba0"]
        for prefix, groups in (("", blocks[:5]), ("sha256:", blocks)):
            source = prefix + "".join(groups)
            self.assertEqual(self.check_copy(source, *groups).returncode, 0)
            if prefix:
                self.assertNotEqual(self.check_copy(source, prefix + groups[0], *groups[1:]).returncode, 0)
            for wrong in (groups[::-1], groups[:-1],
                          [groups[0] + groups[1], *groups[2:]],
                          [groups[0][1:], *groups[1:]], ["ba1338ef", *groups[1:]]):
                result = self.check_copy(source, *wrong)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")


class InstalledReviewPath(unittest.TestCase):
    def test_review_skill_advertises_its_generated_location(self):
        import json

        root = SKILLS.parents[2]
        profile = json.loads((root / "profiles/gabedave.json").read_text())
        plugin = profile["plugin_name"]
        relative = "skills/pre-push-review/SKILL.md"
        entry = (root / "plugins" / plugin / relative).read_text()
        installed = "/".join(("$CODEX_HOME/plugins/cache", profile["marketplace"],
                              plugin, profile["plugin_version"], relative))
        self.assertIn(installed, entry.split("---", 2)[1])

    def test_audit_command_points_to_bundled_helper(self):
        import json
        import shlex
        import subprocess
        import sys
        import tempfile

        root = SKILLS.parents[2]
        for name in ("gabedave", "example"):
            path = root / "profiles" / (name + ".json")
            profile = json.loads(path.read_text())
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp).resolve() / "output"
                subprocess.run([
                    sys.executable, "-B", str(root / "foundation/render.py"),
                    "--profile", str(path), "--output", str(output),
                    "--source-commit", "1" * 40,
                ], capture_output=True, check=True)
                plugin = profile["plugin_name"]
                home = Path(tmp).resolve() / "codex home"
                cache = home / "plugins/cache" / profile["marketplace"] / plugin
                cache.mkdir(parents=True)
                installed = cache / profile["plugin_version"]
                (output / "plugins" / plugin).rename(installed)
                skill = installed / "skills/pre-push-review"
                audit = (skill / "references/high-risk-audit.md").read_text()
                lines = [line for line in audit.splitlines() if line.startswith("python3 -I -B ")]
                self.assertEqual(len(lines), 1)
                command = shlex.split(lines[0].replace("$CODEX_HOME", str(home)))
                helper = skill / "scripts/check_review_identity.py"
                self.assertEqual(command[:4], ["python3", "-I", "-B", str(helper)])
                blocks = ["1234abcd"] * 8
                snapshot = "sha256:" + "".join(blocks)
                result = subprocess.run(
                    [sys.executable, *command[1:4], snapshot, *blocks],
                    capture_output=True, text=True, check=True, cwd=home,
                )
                self.assertEqual(json.loads(result.stdout)["final_snapshot"], snapshot)
