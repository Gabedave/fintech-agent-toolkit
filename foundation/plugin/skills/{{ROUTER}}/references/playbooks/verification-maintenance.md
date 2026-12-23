# Verification maintenance

Read [delivery and authorization](../playbooks.md#delivery-and-authorization) before executing these steps, including direct entry.

1. Use `$how` to trace the affected proof boundary, then run `$maintain-verification` for the affected features and dependent proof boundaries; expand to every feature only for an explicit full audit, shared verifier changes affecting all features, or evidence of systemic drift. An accepted verification decision bounds this trace and avoids redesign; it does not replace checking current source and test identities.
2. Compare mapped entry points and proof claims with current source and tests.
3. Run the verifier doctor/plan surface and one safe live or automated pass per selected feature where available. Record these checks as ordinary verification. The [resource lifecycle](../implementation-readiness.md#resource-lifecycle) field `repository-proof` applies exclusively to a material growth bound.
4. Classify each feature as clean, changed, or blocked; distinguish product regressions from verifier defects and environment failures.
5. Change only verifier-owned assets during a verifier-maintenance task unless product changes were separately authorized.
