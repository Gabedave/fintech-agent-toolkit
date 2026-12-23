---
name: pre-push-review
description: Review, repair, and verify {{AUDIENCE}} changes before push. Automatic final gate for code, tests, migrations, configuration or infrastructure changes. Read-only tasks require explicit request. Use the listed path verbatim. In Codex locate this skill at $CODEX_HOME/plugins/cache/{{MARKETPLACE}}/{{PLUGIN_NAME}}/{{PLUGIN_VERSION}}/skills/pre-push-review/SKILL.md.
---

# Pre Push Review

Under a command cap, read required `references/` and small permitted source files together in one numbered read. Reserve the ID check, baseline and distinct probes. Never claim defect-free software.

## Scope and snapshot

1. Read applicable repository instructions and recover the independently fixed acceptance criteria.
2. Inspect the complete intended diff, including untracked files, against the correct merge base.
3. Exclude unrelated work. Record the commit or diff identity. Reserve one permitted call for the audit’s immutable ID check.
4. For PRs, independently resolve the default and selected base. Inspect all candidate commits and the full diff against that base. Require a user or ticket override for other targets. Unexplained branch-only commits block readiness.
5. Classify risk as low, medium, or high. Authentication, authorization, money movement, schemas, migrations, concurrency, destructive operations, and infrastructure are high risk.
6. For high risk, read [the audit](references/high-risk-audit.md) with the review protocol before running checks. Complete it before verdict. Reuse pre-edit evidence. Prose cannot replace missing proof.
7. For contested or high-risk designs, inspect the caller-facing model, alternatives, rejected directions, compatibility plan, and invalidation signals. This skill replaces separate adversarial review.
8. For high-risk implementation, require the completed pre-edit readiness table: definitive rejection, ambiguous outcome, replay/idempotency, concurrent ownership, and state/identity fencing, each bound to named executable evidence. A table first assembled after implementation is a workflow finding even when the final behavior is correct.

## Verify and review

- Run focused checks that establish the candidate is coherent.
- Derive the review scope from requirements and actual producers/consumers before selecting mapped checks. Apply the changed-boundary proof rule in [the review protocol](references/review-protocol.md); passing nearby tests does not confirm a critical behavior they mock or omit.
- When permitted and available, give one isolated reviewer requirements, repo rules, stable diff, risk and results without implementation conclusions. Keep the first pass read-only. For PR delivery also [review the draft](../{{ROUTER}}/references/pr-authoring.md#independent-review).
- Require every blocking finding to include location, failure scenario, severity, evidence, and remediation direction.
- Reproduce critical and major findings when practical. Challenge speculative findings with repository or authoritative evidence.
- Fix only in-scope blocking findings, rerun affected checks, and ask the same reviewer to reconsider disputed or repaired blockers.
- Reject unexplained parallel APIs, duplicated authority, unowned mutable state, proof weakened to match a regression, and implementation friction that invalidates the recorded architecture.
- Inspect the selected repository capability profile before expensive checks. A blocked or undeclared required capability remains incomplete evidence and cannot be relabeled as a product pass.
- For non-trivial implementations, apply [the decision-record policy](../architect/references/decision-records.md) to the actual diff. Report `ADR required: <path>` or `ADR skipped: <concrete reason>`. Check required records and any consequential trail against their evidence, ownership, current design, and review status. A required ADR missing from the candidate or an unresolved assessment blocks readiness. Routine fixes covered by an existing ADR need a link, not a duplicate record.

Always read [the review protocol](references/review-protocol.md) for severity, changed-boundary proof, reporting, and completion rules. Include the audit above only at high risk. Read [references/external-evidence.md](references/external-evidence.md) only when a material conclusion depends on current, version-specific, security-sensitive, standards-based, or locally unavailable facts.

## Final verification

Freeze the final diff and run the broadest checks proportionate to risk. Confirm no secret, customer data, generated noise, or unrelated file entered the change. Do not commit, push, open a pull request, merge, or deploy unless the user authorized that action.

For an authorized push, this skill owns the single synthetic-merge check. Follow [merge readiness and reuse](../{{ROUTER}}/references/implementation-readiness.md#synthetic-merge-readiness); other skills consume that result. Branch-only success never substitutes for combined-tree proof.

For toolkit plugin-behavior or review-gate/evaluator changes, read [toolkit verification](references/toolkit-verification.md) before selecting checks. Its full installed-candidate and applicable review-quality gates remain mandatory before team-ready or release claims.

Use the protocol's compact review record, expanding high-risk or repaired reviews rather than omitting their evidence. Place that record according to [evidence destination](../{{ROUTER}}/references/acceptance-and-evidence.md#evidence-destination). End with exactly one status: `STATUS: READY FOR TEAM REVIEW`, `STATUS: NOT READY FOR TEAM REVIEW`, or `STATUS: REVIEW INCOMPLETE`.
