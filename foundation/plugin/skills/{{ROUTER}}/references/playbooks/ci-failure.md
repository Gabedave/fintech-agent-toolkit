# CI failure

Read [delivery and authorization](../playbooks.md#delivery-and-authorization) before executing these steps, including direct entry.

1. Confirm the failing check belongs to the latest commit.
2. Reproduce the exact command locally when practical.
3. Classify product failure, test defect, infrastructure, configuration, superseded result, or flake from evidence.
4. Separate a diagnosis from a mandate to repair. When an authorized repair has unknown scope or consequences, keep the [ADR decision](../../../architect/references/decision-records.md#classification-precedence) open until discovery. Classify it with risk and resource growth before editing. A failing check alone cannot establish that a fix is routine.
5. For an authorized repair select the affected repository’s `verify-*` skill in the plan. When the defect is unknown, use its capability and selection guidance now, then choose mapped features after diagnosis. Run the applicable checks before `$pre-push-review` and delivery. Diagnosis or monitoring alone grants no repair permission.
6. Use `$ci-babysit` to follow new runs and review threads.
