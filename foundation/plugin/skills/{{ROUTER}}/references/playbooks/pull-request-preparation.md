# Pull-request preparation

Read [delivery and authorization](../playbooks.md#delivery-and-authorization) before executing these steps, including direct entry.

1. Resolve the repository's default branch from the authoritative host and choose it as the PR base unless the user or ticket explicitly names another target; record the source of any override. A report of the host default or a previously used base does not direct a deviation.
2. Fetch the exact selected base, refresh or rebuild the candidate from it, and resolve conflicts deliberately. A local checkout, branch name, or earlier PR base does not select the target.
3. Compare the candidate commit set and complete diff with the selected base. Remove unrelated branch history instead of retargeting it into the pull request.
4. Confirm the worktree contains only the intended change and ordered, reviewable commits.
5. Run focused and proportionate broad verification. [Draft the PR](../pr-authoring.md) from the criterion record and repository template. Supply it to the existing reviewer as claims to check.
6. Obtain the current synthetic-merge result through `$pre-push-review`; reuse an unchanged result under its invalidation rules. Branch-only success does not establish push readiness.
7. Invoke `$pre-push-review`, including the pre-edit adversarial proof gate, capability report, synthetic-merge result, and any contested or high-risk invariants in its scope.
8. Push and open or update the pull request only as authorized by the delivery policy and the user. For new implementation with PR delivery, retain permission to open the resulting PR while checking the host for an existing match. A branch alone cannot establish a match. When an existing PR is identified, update it and withhold duplicate creation. Never infer merge or deploy authority.
9. Read the pull request back from the host and confirm its actual base, head branch, and exact head SHA before reporting or starting CI follow-through. Check the [hosted description and evidence](../pr-authoring.md#hosted-readback).
