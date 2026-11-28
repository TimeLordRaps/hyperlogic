# Reasoning-parity research handoff

2026-09-28, checkpoint 1; refreshed 2026-11-04 at checkpoint 2 (see the refresh section at the end). Objective: investigate Tyler Roost's proposal that
every existing thing requires at least two reasons, with explicit
countermodels and conditional proofs. Only the general statement was
carried into the research; personal examples are not inputs or evidence.

Coordinate (2026-09-28): repository `TimeLordRaps/hyperlogic`, remote
`https://github.com/TimeLordRaps/hyperlogic`, branch `main`, base commit
`ab6f5de054566bf819813028a3da66080d8210b8`. The checkout was already ahead
of its remote with unrelated workflow, family-site, README, and script
edits plus an untracked shadow-ground file. Preserve those changes. No
commit or push was authorized or performed for this research.

Owned additions: [research note](docs/research/REASONING_PARITY.md),
`experiments/__init__.py`, `experiments/reason_plurality.py`,
`tests/test_reason_plurality.py`, this handoff, the research entries in
[TECHNICAL_DEBT.md](TECHNICAL_DEBT.md), and
`validation/reason_plurality/`. The additive files can be removed to roll
back this work without touching the native implementation or existing edits.

The baseline ran 64 tests successfully. New tests were observed red with
the missing research module, then green after implementation. The
[receipt](validation/reason_plurality/receipt.json) binds the resulting
suite, environment, timeout bounds, and source fingerprints. The
[results](validation/reason_plurality/results.json) contain explicit cases
and a finite census; the [test log](validation/reason_plurality/pytest.log)
records the full suite. Full-suite timeout: 120 seconds overall and
30 seconds per test through the installed timeout plugin. No background
test process is intentionally left running.

Decisions: use the title “reasoning parity” without assuming evenness;
distinguish alternative explanations, joint support, and individual
necessity; preserve unknown counterfactuals; label proofs as conditional
[FRAME] results with native grounding [OPEN]. The example of one ground
refutes unrestricted entailment, not a universal metaphysical thesis with
additional unstated premises. Distinct roles and bundled labels do not
create a second independent reason by themselves.

Exact next action (2026-09-28; the choice is Tyler-reserved, see the refresh section): choose a bounded, independently specified example and
justify its units, fixed background, and admissible interventions before
measuring or inferring outcomes. Test whether the conclusion survives a
change in explanatory scale. If advancing to a native result, supply an
explicit reason-relation interpretation first; do not use the number of
triangle registers as a substitute. The next rotating audit is due at
checkpoint 7 under the recorded draw of 6; it is not yet due at the recorded checkpoint 2.

## Refresh, 2026-11-04 (checkpoint 2)

Coordinate: branch `codex/autopulse-20261104-1934`, created from local `main` at `81987c0` (tag `clean-root-2026-10-20`). That commit is unsigned and is not rewritten here. The branch tracks `origin/main` with no ahead or behind count from the local tracking ref; no fetch was run and nothing is pushed. Base commit `ab6f5de` does not resolve in this repository (OBSERVED). The owned research files are tracked at `81987c0`. Whether `81987c0` includes the unrelated workflow, family-site, README, and script edits described on 2026-09-28 is UNKNOWN, and this refresh does not claim it. The shadow-ground file is tracked at `81987c0` as [P0_shadow_ground.hm](P0_shadow_ground.hm). Its owner is not recorded here.

Verification at this HEAD: `python -m pytest -vv -s --durations=10 -rfEs --timeout=30 -p no:cacheprovider` in the repository root gives 82 passed, 0 failed, 0 errors, 0 skipped, exit 0, in 0.39 s, under Python 3.12.8 and pytest 8.3.5 (OBSERVED from the saved log). The 18 tests in [test_reason_plurality.py](tests/test_reason_plurality.py) are included. The 64 baseline tests recorded on 2026-09-28 plus these 18 match the total (DOCUMENTED plus OBSERVED). The run prints one PytestDeprecationWarning about the unset `asyncio_default_fixture_loop_scope` option. It is a warning, not a failure, and it is not a skip.

Debt rows, read live: RPL-001, RPL-002, and RPL-003 are OPEN. RPL-004 and RPL-005 are PARTIALLY_GUARDED. No row changed in this refresh.

Reasoning-parity options (drafts only; none is selected or started; the choice is Tyler-reserved):

Option A, combustion. Units: fuel, oxidant, and ignition source, each declared as a stable condition. Fixed background: pressure and temperature range. Outcome: sustained flame. Joint necessity is expected but must come from a supplied table or an external observation, not from this repository. It advances RPL-002, because each removal is physically meaningful, and it tests a scale change from a candle to a furnace. Every claim stays conditional on the supplied table.

Option B, formal bundling test. Units: three Boolean conditions in a stipulated finite table, with a declared identity rule and one bundling transformation that merges two units into one. It advances RPL-001 (renaming keeps counts; bundling can change them) and RPL-005 (completion of partial tables) with no external claim. It hardens the checker and does not move the universal thesis.

Option C, native boundary first. Hold every example until a source-adequate reason-relation interpretation is supplied under RPL-003. The units cannot be justified until the relation is fixed. It needs an external source for that relation, which this repository does not contain, and it produces no example result in this round.

Next exact action: Tyler selects one option or declines all three. Until then no example is started and no native or universal claim is made. The checkpoint 7 audit is unaffected by that choice.
