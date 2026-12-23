# UI verification evidence

Use this record for changed web or native mobile behaviour. The repository verifier owns the exact launch, test, browser, simulator, and cleanup commands. Select the affected feature and the surface a user touches before running a check.

| Field | Record |
| --- | --- |
| Identity | Exact candidate commit or dirty-diff identity, feature-map ID, and design reference when visual fidelity is claimed. |
| Surface | Local build or development scheme, platform and device or browser and viewport, test identity, and whether external responses are real or repository-owned doubles. |
| Journey | The entry point, user action, expected visible result, observed visible result, and any relevant backend or stored side effect. Include the changed success, failure, retry, cancellation, and back-navigation states that matter to the change. |
| Checks | Exact commands and exit results, plus the runtime drive result. A passing unit test does not stand in for a browser or device step. |
| Artifact | A privacy-safe screenshot, video, trace, or deterministic test result that lets a reviewer inspect the action and outcome. State its location and retain it through cleanup. |
| Verdict | `confirmed`, `partial`, `unverified`, or `failed`, with the untested platform, state, or real contract named explicitly. |

Check one affected platform for a platform-specific change. For shared UI, cover each platform whose rendering or navigation can differ, or label the untested platform `unverified`. On web, exercise the relevant desktop and narrow viewport when layout can change. On mobile, inspect safe areas, small screens, and large text when layout can change. Check keyboard or assistive focus when controls, dialogs, or navigation change.

For exact visual-parity claims, capture a fixed baseline before the change and compare equivalent states, data, fonts, viewport, and scale with an image diff. Keep baseline changes separately reviewable. Ordinary UI work needs a design-reference comparison and inspectable visual evidence, not a zero-pixel-diff gate.

Use isolated non-production identities and safe data. Keep customer records, credentials, biometric material, payment references, and sensitive traces out of evidence and pull requests. If the app or required device cannot run, record the blocker; do not label a source test or another platform as runtime confirmation.

## Runtime coverage

Classify each claim by the environment actually exercised.

| Level | Scope | Evidence |
| --- | --- | --- |
| 1 | Component test | Assertions on isolated logic or rendering |
| 2 | Runtime harness | Real component in a test shell, with synthetic navigation or dependencies |
| 3 | Application journey | Enter through the actual app, navigate the affected flow with synthetic data and inspect the result |
| 4 | Integrated journey | Drive that app through the isolated backend and verify its resulting durable effects |

For consequential customer-facing changes target at least level 3. Require level 4 when the integration carries material risk. Separate client and server tests cannot jointly establish a level 4 run. Record a missing level as a gap and keep required proof incomplete. Name the actual external doubles even at level 4.

For a visible defect capture comparable before and after states where practical. For important multi-step flows use ordered screenshots or a recording. Caption the action, expectation and observation in visible prose. After each revision check changes to the flow, dependencies, fixture and build. Recapture affected states on the final relevant revision. Label superseded images as historical, retain their original identity and never use them to confirm the final behaviour.

## Publish review captures

Inspection alone leaves uploads, PR edits and cleanup unauthorized.

Keep transfer capability, retry inspection and final publication proof separate. The pre-transfer saved-state check applies only when resuming an earlier attempt. It is inapplicable on a first upload or when no transfer remains. Knowing the CLI supports attachments says nothing about the saved PR body. Always verify the final publication.

Track each upload separately from the saved description. An upload receipt proves a file exists. After an interrupted transfer, inspect the saved PR body before transferring anything else, even if some URLs are known. Reuse those URLs. A plan to inspect later leaves that check outstanding.

Record description, rendering and destination access separately. A saved URL alone cannot establish rendering or access. Compute completion last, using the first matching row. A blocked check and pending completion contradict each other because blocked takes precedence over pending.

| Evidence now | Completion |
| --- | --- |
| Any required check is blocked, including unavailable rendering or destination access | `blocked` |
| No blocker, but captures, uploads or required checks remain | `pending` |
| Captures complete and every required check verified | `verified` |

Keep generated review captures in ignored or temporary storage. For authorized publication, use labeled GitHub PR attachments; commit images only when they are intentional maintained assets or the user explicitly requests repository storage. Carry the evidence record above into the PR description and final handoff, including the captured revision, synthetic-data context, and limitations.

1. Select the user's explicit upload method first. An explicit browser method goes directly to authenticated browser upload; CLI source is `none` and capability is `not-applicable`. When the method is unspecified or CLI is selected, inspect `gh pr create --help` or `gh pr edit --help` for `--attach`. When that native capability is established and fits the selected method, invoke it directly with `--body-file` and repeated `--attach` flags; creating a redundant upload helper adds no capability. Markdown references to those local paths are rewritten to uploaded URLs; preserve descriptive labels. Unknown support requires discovery first. See [GitHub's attachment documentation](https://docs.github.com/en/github-cli/github-cli/attaching-files-with-github-cli).
2. If the installed CLI lacks attachment support, check the official current CLI. Use a checksum-verified official binary in temporary storage when installation is authorized; otherwise use an available authenticated browser upload or report the concrete limitation. Honor the user's selected upload method. After a stalled upload, inspect what saved before retrying; reuse confirmed uploads and upload only missing files. Switch to a supported alternative after a repeat failure rather than repeating an unchanged transfer.
3. Read back each hosted attachment before checking its rendering and access. Confirm the hosted PR description contains every expected label and persistent attachment URL, with no local paths or upload placeholders. Verify images render in the authenticated PR view. For private repositories, verify access in each destination repository's scope before reusing an attachment across PRs.
4. Retain the originals and existing evidence until the replacement attachments and context are verified. If verification is blocked, report the missing check and keep the evidence. Remove obsolete committed captures only as a scoped normal commit after verification, preserving history and any intentional maintained assets.
