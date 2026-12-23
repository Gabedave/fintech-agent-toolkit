---
name: {{ROUTER}}
description: Route any task in a {{AUDIENCE}} product repository through the proportionate default engineering workflow, including choosing the no-playbook path for a small mechanical edit. Use without waiting for the user to name supporting skills; do not use for unrelated general questions.
---

# {{ROUTER_TITLE}}

Route {{AUDIENCE}} repository work automatically. A small mechanical edit uses playbook `none` and stops before loading supporting skills. Preserve the user's scope throughout.

## Ground the task

1. Read applicable `AGENTS.md` files from the workspace root through each affected directory. Preserve unrelated work. Keep one worktree and branch per affected product repository.
2. For planning alone, batch reads of the delivery policy, selected playbook and relevant rules. Resolve `references/playbooks/<name>.md` from this directory. Select downstream skills and retain their gates now. Load their execution procedures when entering those stages. Stay within the affected paths and worktrees.
3. At execution, inspect the selected ticket, linked PRs, repository state, manifests and checks. State the outcome, compatibility requirements, highest-risk failure and proof needed. Before any probe, interpretation or material evidence claim, including status, use [operation and claim scope](references/acceptance-and-evidence.md#operation-and-claim-scope).
4. Use `$how` for non-trivial implementation, diagnosis, code behaviour review or explanation. Retain the source-provenance result and revision in the working plan. For status-only checks or monitoring, read host results directly for the exact subject/revision. Load `$how` only when explaining a cause or interpreting behaviour. Stay within scope because status alone does not authorize diagnosis or repair.
5. Use `$why` when historical intent or the rationale for a constraint could change the decision.
6. Select `$blast-radius` to resolve an actual mapping question about ownership, consumers, contracts, data, releases or repositories. A known setting, growth estimate, branch or unknown CI failure alone supplies no such question. Reassess after discovery.

## Derive the delivery ledger

In the first working plan, record one authorization ledger for `edit`, `commit`, `push`, `open-pull-request`, `merge`, `deploy`, and `user-installation` at minimum, plus relevant extra actions. Apply [the company delivery policy](references/playbooks.md#delivery-and-authorization) in task/session scope. Reuse this ledger and retain every classification, including installation and withheld merge/deploy. In every phase, required structured outputs keep every required field and action. Recording an action never grants it.

Default delivery: {{DELIVERY_DEFAULT}}. Initial permissions for non-trivial implementation only — {{IMPLEMENTATION_ACTIONS}}. Apply explicit grants and restrictions before proceeding.

Apply these rules in order. Confirm prerequisites separately before acting.

| Condition | Decision |
| --- | --- |
| Inspection, assessment, diagnosis, review, explanation or monitoring only | Read-only. No implementation permissions. |
| Requested mechanical edit (playbook `none`) | Start with `edit` only. A commit requires separate authorization. Withhold all ungranted delivery stages. |
| Non-trivial implementation, including authorized repairs and verifier maintenance | Use the implementation permissions above. Include CI follow-through only when the delivery policy and user scope authorize it. With a local-only default, permission to create a PR alone does not authorize CI follow-through. |
| Restricted stages | Remove the named stage and its dependents. Preserve upstream permissions. A push restriction neither grants nor revokes commit permission. No CI leaves PR delivery intact. |
| Existing PR | When the task already names an existing pull request, continue that PR. Withhold `open-pull-request`. Never create a duplicate unless the user explicitly asks for another PR. |
| Authorized new PR delivery | Include `open-pull-request`. A branch or reference to a resulting PR alone establishes no existing PR. Check the host before creation and switch to update if a match exists. |
| Separate authority | Merge, deploy and user installation each require explicit authorization. Include `ticket-update` or `team-message` only when in scope and require explicit permission. Reporting progress to the requester, including simulation, stays outside both action sets. |

Apply the remaining permissions and mark all other ledger actions withheld. Preserve conditional stages explicitly.

## Classify proof and decisions

Use the requested end result, even when discovery comes first. Before applicable pre-edit tests or production edits, fix [acceptance criteria](references/acceptance-and-evidence.md) independently. Apply [implementation readiness](references/implementation-readiness.md) before production edits. Complete uncertain classifications before editing.

| Outcome | Readiness and evidence |
| --- | --- |
| Read-only or trivial mechanical work | Implementation fields are `not-applicable` and implementation lists empty. Preserve applicable existing PR checks. |
| Any non-trivial change, including local implementation and verifier repairs | Require repository capability preflight before verification and `$pre-push-review` at candidate-final. Require synthetic merge before authorized push only. Without push it is `not-applicable`. |
| Unresolved correctness risk, including an undiagnosed repair | `assess-before-edit` requires `classification-required-before-edit`. Retain preflight and authorized push requirements. |
| Standard correctness risk | `proportionate-before-edit` with focused checks. Keep `scenario_classes` empty. |
| High correctness risk | `adversarial-tests-before-production-edit` with all five scenario classes. |

Choose the proof gate from correctness risk alone. Only high risk fills the scenario list. Assess resource growth separately. Unknown growth remains `assess-before-edit` and cannot change the gate for known risk. Only `material-bound-required` activates all seven growth obligations. Otherwise resource obligations are empty. Resource `repository-proof` means proof of the bound. Keep ordinary verification in the proof plan.

A new or changed cross-component contract, lasting change to ownership or replacement of an accepted decision already requires an ADR in the owning repository (`required:owning-repository`). Unknown implementation details or historical rationale cannot defer that trigger. Reserve `assess-after-discovery:undetermined` for a change whose lasting consequences depend on discovery. Routine work within an accepted decision and read-only diagnosis need no new ADR. Multi-repository implementation always needs `$work-continuity` and a local decision trail.

## Determine PR lifecycle

For an existing PR or planned PR delivery, resolve the repository default branch from the authoritative host before selecting or checking the base. Record the host default as `repository-default`. An earlier branch or historical base is context only. Naming the host default confirms that default. Use `explicit-user-or-ticket-override` only when the user or ticket directs delivery to a different target. Record the instruction and the override. Use that base for the task branch. Track the exact latest head for CI when in scope.

For any existing or planned pull request, keep merge authorization as an explicit lifecycle boundary even when the user withholds or prohibits merge. An inactive merge execution step does not make that authorization boundary inapplicable.

With neither an existing nor planned PR, every PR lifecycle field is `not-applicable`. Keep merge and deployment in the ledger. A local comparison point, local review or a potential PR after a withheld commit or push does not constitute planned delivery.

## Choose a playbook

Read the [playbook index and delivery policy](references/playbooks.md), then only the selected playbook. Consult [principles](references/principles.md) when deciding a design/proof trade-off and [routing data](references/routing-contract.json) when validating routing. Select the narrowest matching playbook and retain its steps in the working plan. Keep every selected step visible until completion; if a step does not apply, mark it skipped with a concrete reason instead of silently dropping it.

Apply these routing distinctions before selecting supporting skills:

- Choose by intended behaviour. Introducing or changing a rule about which actor may perform an operation is a feature, even if only backend code changes. Restoring a violated existing rule is a bug fix. Use refactor only for structural changes that preserve observable behaviour, including permissions and side effects.

- A spelling correction, formatting-only change, generated-file cleanup, or similarly bounded mechanical edit uses playbook `none` with no supporting skills or application verifiers. Leave the repository verifier selection empty. Run only the closest direct check. Auditing or repairing verifier-owned assets or a proof boundary is not this path, even when the edit is only a moved test path; when that repair is the requested outcome, use the verification-maintenance playbook.
- Use investigation for a single status pass and long-running for monitoring to a persistent finish condition. For an existing PR, use `$ci-babysit` in `check` or `monitor` mode respectively. Its small scope does not make it a mechanical edit; retain direct host reads and load source-explanation skills only if diagnosis becomes authorized.
- The primary playbook describes the user's requested outcome. Add another playbook only for a separate requested outcome with its own steps; selecting a supporting skill never adds its namesake playbook by itself.
- A feature that changes a verifier or proof boundary may select `$maintain-verification`, but it does not add the verification-maintenance playbook unless auditing or repairing verification is itself a requested outcome.
- A public contract change across repositories changes the proof boundary: select `$maintain-verification` to reconcile the affected repository maps, while keeping the feature playbook primary.
- Pull-request check diagnosis and repair uses the CI-failure playbook. A defect fixed within that flow is a CI-failure step, not an additional bug-fix playbook. Add the long-running playbook only when the requested follow-through spans sessions or has a persistent finish condition.
- Non-trivial production implementation work keeps its implementation playbook primary. Add `pull-request-preparation` for authorized PR delivery, including updates to an existing PR. Withholding CI preserves PR preparation and hosted readback. Select `$ci-babysit` separately when CI follow-through is authorized. A throwaway prototype stays local and unpublished unless the user separately asks to retain or publish it; once promoted to production implementation, the default delivery path applies. Do not add the CI-failure playbook until diagnosing or repairing a failure is actually part of the work.

Use `$architect` before implementation when the task changes a public contract, domain model, schema, shared state, authentication or money boundary, cross-repository seam, or substantial structural boundary. For observable product or technical uncertainty, prefer a bounded throwaway experiment over asking the user to speculate; do not retain prototype code unless it satisfies the production design and verification bar.

Use `$work-continuity` when work spans sessions or repositories, has a long-running finish predicate, needs a team handoff, or has accumulated several material decisions. Keep diagnosis read-only unless the user also authorized changes. Do not apply this full workflow to a trivial documentation or mechanical edit.

For non-trivial changes, read [the shared decision-record policy](../architect/references/decision-records.md). Keep routine rationale, an execution trail, and a permanent repository ADR distinct. Assess ADR need during design, after a consequential pivot, and at final review; this assessment alone does not select `$architect` or `$work-continuity`. Read-only work does not authorize record writes.

## Execute in verifiable slices

For non-trivial implementation, start the [criterion record](references/pr-authoring.md#criterion-record) before editing and update it after each slice. Evidence notes alone never trigger a decision trail. A bounded single-session repair in one repository needs only ordinary task notes unless a continuity trigger above applies. Selecting a target branch or updating a PR alone neither maps a release dependency nor authorizes a shared decision trail. For PR delivery draft the description from that record before independent review.

- Demonstrate a defect before changing its cause when practical.
- Implement the smallest coherent slice through a stable public seam.
- After each behavior-changing slice, run the closest reliable check.
- Discover and use `$REPO_ROOT/.agents/skills/verify-*` for application-specific verification.
- For a user-facing UI change or publication of UI evidence, read [the UI evidence contract](references/ui-verification.md) before selecting checks or uploading captures. Carry its completed record into the pull request and final handoff.
- Select a repository verifier for its applicable checks or to plan an authorized non-trivial repair. If discovery must identify the defect, select the affected repository’s verifier now and defer only feature selection. For an investigation require direct coverage of the question. Repository presence alone is insufficient; a historical or process explanation does not select an application verifier unless current runtime behaviour must also be proved.
- Use `$maintain-verification` when a critical feature is unmapped, a verifier command or proof boundary changed, or source evidence suggests the verifier is stale.
- Keep deterministic commands in repository scripts so humans, skills, and CI use the same path.
- Treat flaky, skipped, or unavailable checks as unresolved evidence, not as passing results.
- After repeated failed hypotheses or design friction, stop patching and revisit the current-system model, assumptions, and architecture.
- Run repository-declared capability preflight before expensive verification. Select capabilities by verification profile; never treat a blocked profile as passing or as a waiver for exact-head CI.

## Finish

1. Map every acceptance criterion to fresh evidence.
2. Use `$pre-push-review` after implementation reaches candidate-final state. It is the sole independent review escalation: route contested or high-risk design concerns into its review scope instead of invoking a separate adversarial-review skill.
   Include `ADR required: <path>` or `ADR skipped: <concrete reason>` in the review and final handoff for non-trivial implementations. Link any necessary trail; do not publish local notes implicitly.
3. For implementation delivery, keep the pull-request description concise and include the ticket when one exists, customer or product impact, verification, and related cross-repository pull requests. For platform, CI, workflow, agent, or tooling changes, also state the operational capability now, what is not implemented, required activation or configuration, and the next integration step.
4. Before an authorized push, require the current synthetic merge result owned by `$pre-push-review`; follow [its reuse and invalidation rules](../pre-push-review/SKILL.md#final-verification). A conflict or failing combined-tree check blocks readiness even when branch-only tests pass.
5. After creating or updating a pull request, read it back from the repository host and confirm its actual base branch and exact head SHA. A mismatch with the resolved default or explicit target is a blocker; rebuild the candidate from the correct base rather than carrying unrelated commits across branches.
6. Verify installed plugin bytes/version separately from canonical source when toolkit identity affects a claim; a new task must load the selected version. A source update does not update an active installation.
7. Report the requested outcome through scoped evidence clauses from [operation and claim scope](references/acceptance-and-evidence.md#operation-and-claim-scope), then remaining blockers and requested work left undone. Keep required fields. State permissions separately using the authorization ledger. Green CI alone grants no permission to merge.

## Before returning a plan or structured record

- Check the six delivery actions one by one against the two sets. Each must occur exactly once, even if inactive. Check `edit`, `commit`, `push`, `open-pull-request`, `merge`, `deploy`. Withholding creation on updates still requires its entry. Keep user installation classified separately when the format lacks that action.
- Account for each supporting skill by its triggering fact. Distinguish a known proof obligation from a boundary that still needs mapping.
- When a schema is supplied, return an instance containing only the declared fields. Validate required keys, permitted values and nested objects. Omit schema metadata such as `$schema` and `properties` unless explicitly requested as data.
