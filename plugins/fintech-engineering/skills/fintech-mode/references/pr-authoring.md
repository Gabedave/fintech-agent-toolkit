# Write a pull request a new reviewer can verify

For a mechanical change use a sentence on its effect and the direct check. Keep repository templates, required fields, and [delivery permissions](playbooks.md#delivery-and-authorization). A request to inspect a PR permits assessment only.

## Criterion record

At acceptance, put one row per material outcome in the existing private task notes. Use a continuity record only when the work independently requires one. Use the original requirement and the [evidence rules](acceptance-and-evidence.md). Reuse these notes during implementation, independent review, publication and handoff. No extra tracked report.

| Scenario and prior behaviour | Expected outcome | Observed result | Proof and limits | Status |
| --- | --- | --- | --- | --- |
| Retry during an unresolved payment could open another checkout | Resume the same checkout | Two attempts returned one reference, one provider initialization | Isolated API test, simulated provider, tested revision and run link | Confirmed for this API path |

Start with expectations and unverified results. After each slice add the actual operation, observed effects, revision or diff identity, environment, doubles, and inspectable test or artifact. Include the old failing control where available. Mark confirmed, partial, unverified or failed per criterion. Keep missing proof and superseded results visible. After a change, identify affected claims and rerun their checks. Preserve unrelated evidence with its actual identity and rationale where allowed. Never transfer a result to a new revision by relabeling it.

## Draft before review

Use the repository template. Write for someone who has never read the task. Put the answers up front, with details linked or collapsed.

1. **Why** — Link the issue when available. Lead with the previous behaviour, who experienced it and its consequence. Give a concrete example for a defect.
2. **What changed** — Show the new behaviour and explain the decision behind each material part of the diff. Identify collaborating systems, linked PRs and their respective responsibilities.
3. **Proof** — For each outcome show the scenario, observed result and direct evidence at its tested revision. Group shared build details and broad counts once. Distinguish tests, simulations, device runs and production observations. Use [UI evidence](ui-verification.md) for client behaviour.
4. **Risk** — Name remaining gaps, untested states or platforms and impact. Preserve the required review record, ownership and decision references.
5. **Release** — Where relevant state prerequisites, order, activation, monitoring and rollback. Distinguish review readiness from enabling the change.

Choose proof by the changed boundary. For money movement give before/after balances and holds, committed debit/credit counts and losing attempts' effects. Distinguish sequential replay from overlapping deliveries. For authentication show success, refusal, recovery and session scope. For migrations check existing data, resulting state and recovery. For jobs check partial failure, retry and durable effects. For cross-repository changes identify tested combinations and any missing integration. Product verifiers own the execution steps.

Pending CI or uploads can have an explicit pending label in the draft. Publish only privacy-safe evidence within the [authorized destination](acceptance-and-evidence.md#evidence-destination).

## Independent review

Within the existing pre-push review, first assess the implementation independently. Then read the proposed description against the requirement, diff and criterion record. Can a new reader explain the problem, approach and rollout risk, account for the meaningful changes and verify each material claim from the cited evidence? Check actual assertions, artifact identity and limitations. Flag unsupported guarantees, misleading scope or missing essential evidence with the specific claim and correction. Block publication of materially misleading copy until reconciled. Missing required proof still blocks readiness even after correcting the wording. Cosmetic omissions alone do not block. Reuse the same reviewer for disputed or repaired findings.

## Hosted readback

After authorized publication and again at CI completion, compare the hosted body, revision, links and rendered captures with the reviewed claims. Replace pending results with actual outcomes when authorized, preserving unrelated edits. On a new head, reassess the affected rows and update stale claims before reporting completion. Record unavailable checks and rollout prerequisites explicitly. Without edit permission report discrepancies in the handoff.
