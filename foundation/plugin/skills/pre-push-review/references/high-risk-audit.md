# High-risk audit

Read this reference only when the candidate is high risk.

## Plan the review

Budget backwards from the evidence each requirement needs. For a small bounded review, use one read for the skill and one combined read for required references and permitted sources. Leave room for the identity check, baseline and each distinct observation. Count every command, including those issued together. Never hide extra probes in a wrapper.

Check whether an independent cause could produce the same result without the changed behavior. Choose inputs that isolate each cause. When two conditions can independently suppress an effect, observing both together cannot establish each condition in isolation. Use existing checks for cases they directly exercise. If a necessary observation cannot fit, report the gap and keep the criterion unverified.

For a standalone review of supplied artifacts, determine which obligations belong to this task. Audit all seven areas against the supplied requirements and actual implementation. A bounded exercise without a production edit has no preceding production change to document. Keep the full readiness requirement for production implementation. In structured records use `not-required` when an ADR obligation does not apply. Use `skipped` when the implementation review assessed and declined an optional record, with a concrete reason. A missing required ADR remains a blocker.

Track the remaining command budget from the first read. Batch required references and permitted source reads together. Number each file independently, including blank lines. For example, use `awk '{print FILENAME ":" FNR ":" $0}' FILE ...` on the permitted files. Some implementations of `nl` reject multiple filenames. Reserve calls for the baseline and distinct probes, including success and refusal paths where relevant. Keep an explicit count before each call, including discovery and unsuccessful calls. Stop before exceeding the limit. If the budget cannot cover all mandatory evidence, report the gap within the full record. Use the documented commands directly with literal arguments. Avoid temporary files, nested scripts and generated command wrappers in a read-only environment. Run the baseline checks once and exercise the changed behaviour through the documented interface with a distinguishing input. Inspect the exit status, actual output and side effects together. A shell startup warning can coexist with successful execution. Check the end of the output for the result before declaring a command blocked. If the result is missing or contradictory, keep that limitation explicit.

## Bind the review to its source

For a supplied immutable snapshot, carry its exact identifier from intake to handoff. When permitted within the command budget, use the [identity check](../scripts/check_review_identity.py) before the baseline. Use the exact installed skill directory. Replace only the final `SKILL.md` in the path just read with `scripts/check_review_identity.py`. In the Codex plugin cache the command is

```sh
python3 -I -B "$CODEX_HOME/plugins/cache/{{MARKETPLACE}}/{{PLUGIN_NAME}}/{{PLUGIN_VERSION}}/skills/pre-push-review/scripts/check_review_identity.py" ORIGINAL BLOCK1 BLOCK2 BLOCK3 BLOCK4 BLOCK5 BLOCK6 BLOCK7 BLOCK8
```

Use the resolved skill path when the shell lacks `CODEX_HOME`. Do not search other installations. Supply the authoritative ID verbatim, then independently read the hex digits in groups of eight from the source, omitting any prefix in the groups. This catches dropped or transposed characters. Use only literal full Git IDs or prefixed SHA-256 digests. Compare its two output fields to the original and reuse them verbatim. It checks format and transcription consistency only. A mismatch requires reconciliation with the source. Never infer artifact integrity from two matching copies. For a changed candidate, establish both revisions separately and repeat affected checks.

Before invoking the helper, count the blocks. A SHA-256 identifier uses eight blocks of eight hex digits, with `sha256:` only on ORIGINAL. A Git commit uses five such blocks. If the helper rejects the input, record the failed attempt and compare both reported IDs directly with the source. Never claim that a rejected check passed.

## Audit the evidence

The pre-edit implementation-readiness table is an input to this audit, not a parallel approval system. Reuse its named reproductions and tests, then account for every area below. For each area retain the authoritative invariant, changed seam, executable evidence, and `confirmed`, `not-applicable`, `unverified`, or `failed` status. A `not-applicable` entry needs brief disqualifying domain evidence; do not silently omit an area.

- states, allowed transitions, and terminal states, including derived outcomes and classifications even when the operation persists nothing;
- ownership, authorization, tenant boundaries, and competing actors;
- transaction, commit, and rollback boundaries;
- known success, known failure, and unknown external outcomes;
- retries, idempotency, deduplication, and partial completion;
- authoritative clocks, deadlines, leases, and expiry behavior;
- recovery, reconciliation, observability, and manual gates. This is one compound audit area: it is applicable when any one of those concerns exists and `not-applicable` only when all four are absent.

Trace applicable invariants through source and tests. Explicitly examine actor interleavings, stale reads or writes, partial commits, retries after interruption, ambiguous provider responses, and clock-boundary behavior. For concurrency or timing, require deterministic coordination such as barriers, controlled clocks, transaction hooks, or equivalent synchronization; sleeps, repeated retries, and stress runs may supplement but cannot be the sole proof.

Apply verdict precedence consistently. A reproduced Critical or Major blocker, failed criterion, or failed invariant makes the candidate `NOT READY FOR TEAM REVIEW`; residual partial or unverified evidence remains visible but does not dilute that definitive rejection. When no definitive blocker is established but a material authoritative invariant or criterion cannot be established safely, use `REVIEW INCOMPLETE`. Use `READY FOR TEAM REVIEW` only when every material criterion and applicable invariant is confirmed and no blocker remains.

## Check the record before returning it

- Anchor each defect at the first changed line responsible for the failure. For a missing operation, cite the branch or call where it should occur. Explain downstream symptoms separately. Copy the location and a short expression from the same numbered source row into each finding. Verify the cited line exists and contains that expression, using the file’s own printed number. Check the upper bound against the last numbered line. Compare to the baseline before citing.
- Reconcile the observed state with the complete expected state from the requirement. A blocking finding must identify the failed criterion and affected invariant. Include reproducible evidence and a remediation direction. Every initial blocker remains `pending` until a response has been reviewed, even when the defect is certain.
- Copy supplied snapshot identities verbatim, including the prefix. For an immutable review both fields must match the original exactly. Check the full value in eight-character groups before returning it. Check every status against its own allowed vocabulary and confirm the verdict and consensus agree with the evidence.
- Return a single complete object for structured review. Include the review record, findings, verdict and limitations together. An unavailable tool belongs in the limitations and verification evidence. Still report every required field. Use only declared fields. Lists of sources contain only sources actually used. With external evidence `not-required`, keep its sources empty and put rationale elsewhere. Keep strings short. Each limitation is a separate JSON string, with its closing quote before the array closes, as in `["Only the local integration was tested."]`. Use an empty array only when justified. Check nested keys and escaped evidence before sending.
