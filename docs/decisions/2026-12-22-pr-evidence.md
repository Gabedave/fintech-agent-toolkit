# Carry acceptance evidence into the reviewed PR

Status: Proposed

A reader can see a green suite and a device screenshot yet still have no way to tell which outcome was exercised, whether it was inside the actual application, or whether the screenshot survived a relevant repair. A template alone cannot recover these facts at publication.

Use one private criterion record from initial expectations through verification and handoff. Draft the reviewer-facing account from that record before the existing independent review. Check the implementation first to avoid anchoring on the author's explanation, then reconcile material claims against the evidence. Read back the published copy after CI. Product verifiers continue to own runtime commands and data.

This adds work for consequential changes and requires recapturing affected states. Keep mechanical fixes short, allow clearly scoped partial evidence, and avoid a second review service or committed evidence files. Revisit if claims still drift between review and publication or the record duplicates product tooling.

See the [authoring workflow](../../plugins/fintech-engineering/skills/fintech-mode/references/pr-authoring.md) and [routing controls](../../tests/test_pr_authoring.py). Roll out through a pinned generated adapter. Revert to the previous reviewed pin and regenerate if the guidance regresses delivery.
