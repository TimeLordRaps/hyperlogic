# Research debt and audit state

This tracker covers the 2026-09-28 reasoning-parity addition. Existing native
graduation obligations remain in [README.md](README.md) and
[VALIDATION.md](VALIDATION.md); their prior status is not changed here.

| ID | Mechanism or uncertainty | Status | Next gate |
|---|---|---|---|
| RPL-001 | Reason count depends on justified ground identity and granularity; different tokens do not prove different causes. | OPEN | Select a bounded example and independently justify its units; test renaming and bundling separately. |
| RPL-002 | Counterfactual intervention may be impossible rather than merely unknown. The current frame supports meaningful interventions with known or unknown outcomes only. | OPEN | Define an admissibility relation before accepting correlated or constrained intervention domains; do not coerce impossible to false. |
| RPL-003 | Host Boolean results have no native reason-for-existence interpretation. | OPEN | Supply a source-adequate bridge before asserting any native or universal theorem. Keep `experiments/` outside the package's ground. |
| RPL-004 | Minimal joint support can be confused with individual necessity; monotonicity is required by the stated implication. | PARTIALLY_GUARDED | Alternative-pair and nonmonotone counterexamples plus exhaustive small-frame checks guard the distinction. Revisit when admitting new intervention semantics. |
| RPL-005 | Incomplete tables can make a support appear minimal by hiding smaller sufficient contexts. | PARTIALLY_GUARDED | The checker requires every proper subset to be known negative; all completions of small partial tables test UNKNOWN retention. Revisit at any sparse or sampled-table extension. |

Checkpoint 1: examined the new support/necessity and missing-data hotspot,
and the adjacent native-package boundary in `DESIGN.md`, `pyproject.toml`,
and the existing report tests. The experiment is additive outside `src/`;
it neither imports sibling fields nor changes native axioms or graduation
status. The finite test alphabet and report explicitly exclude empirical
or metaphysical certification. PowerShell `Get-Random -Minimum 3 -Maximum 8`
drew **6** on 2026-09-28. Next rotating audit: checkpoint **7**. No seed
was supplied; do not redraw to defer the audit. This is this research
addition's local audit state, not a reset of sibling-repository schedules.

Checkpoint 2 (2026-11-04): refreshed the handoff on branch `codex/autopulse-20261104-1934` from `81987c0`. RPL-001 through RPL-005 were re-read live and no status changed. The base commit `ab6f5de` does not resolve in this repository (OBSERVED). The full suite at this HEAD gives 82 passed, 0 failed, 0 errors, 0 skipped, exit 0, which includes the 18 research tests (OBSERVED from the saved log). No PRNG draw was made. The draw of 6 recorded at checkpoint 1 still sets the next rotating audit at checkpoint 7, which is not yet due. The checkpoint count is INFERRED: this refresh counts as one change-and-check increment.
