# Closure leads in: a circuit the closure is not on

**2026-11-28 — research draft.** USER-STATED seeds, from one working session
on 27 and 28 November 2026. Each was given as a guess or a first formulation
and is recorded with its hedge:

- “I think hyperlogic needs its own quadrilateral filtration over its terms.”
- On what the fourth term is: “not tangent to meaning, literally is meaning”.
- “forward is the meaning of something, and backward is the set of all things
  that can have that meaning.”
- Asked whether a sign can exist that nothing forms: “my guess is no there
  must be closure I think”.
- “I think it should be closure leads into the circuit”.

The questions those sentences answer, and every definition below, are worded
by the assistant. The selections are the author's. [FRAME] Nothing here is an
axiom of `L0_triangle.hm`, nothing here changes that file, and the layer's
graduation status is what it was: one criterion of five discharged.

## 1. What changes and what does not

The four axioms do not change. What changes is which structure is intended.

| | Canonical `minimal_model` | `lead_in_model` |
|---|---|---|
| Signs | closure, matter, reading | closure, matter, reading, shape |
| Turn | closure → matter → reading → closure | closure → matter → reading → shape → matter |
| Is the closure on the circuit? | Yes | No. It turns into the circuit and no sign turns back into it. |
| Three turns of the closure | the closure | `shape`, which returns to the closure as a relation and is not the closure |
| A sign called shape | None. The closure stands at that position. | Yes |

In the lead-in structure the sentence “the third reading is a shape again”
(`ax-triangle`'s own comment) lands on a sign. Which register the closure
enters at is a naming choice: closure → shape → matter → reading → shape is
the same structure with other labels, and every result below is unchanged by
it. `turn(closure) = matter` is kept because the canonical structures have it.

## 2. Two candidate clauses

[FRAME] Stated on `turn`:

- **`cl-formed`.** Every sign is the closure turned some number of times.
- **`cl-lead-in`.** No sign turns back into the closure.

Section I of the layer has no numbers to count turns with, so the spelling the
layer could carry uses its own predicate:

```text
for-all x :: Sign:  log-derives(x, closure)              -- cl-formed
for-all x :: Sign:  not log-derives(closure, turn(x))    -- cl-lead-in
```

The first strengthens `ax-stay`. `ax-stay` says `turn(x)` derives from the
closure, which covers every sign that is the turn of something and exempts a
sign nothing turns into. `separating_model`'s `echo` is such a sign, and its
docstring says so: it is “deliberately unreachable from the closure”.

How the clauses sort the structures (OBSERVED, and tested):

| Structure | `cl-formed` | `cl-lead-in` |
|---|---|---|
| `minimal_model` | holds | fails at `reading`, which turns into the closure |
| `collapsed_model` | holds | fails at `closure`, which is its own turn |
| `separating_model` | fails at `echo` | fails at `reading` |
| `lead_in_model` | holds | holds |

On these four structures the two spellings agree. That is an observation about
four structures. For relations entered by hand the spellings can come apart,
and nothing here shows they cannot.

## 3. Meaning as forward reach

[FRAME] The **meaning** of a sign is every sign its turning passes through,
itself included. One sign **means less** than another when its meaning is a
proper part of the other's. The **bearers** of a set of signs are the signs
that can have it: those whose meaning contains it.

This is the definition `hypermath` uses for `~=` on derivation expressions
(claims as the nodes a path visits, compared by proper containment), restated
on `turn`. The match is by construction. It is not a bridge between the fields
and it certifies nothing about either.

In the lead-in structure (OBSERVED):

| Meaning | Signs that have exactly it | Bearers |
|---|---|---|
| matter, reading, shape | matter, reading, shape | all four signs |
| those three and the closure | closure | the closure alone |

Two facts follow from the definitions alone, for any structure, and are tested
only as guards on the implementation:

- **Inversion.** If one sign means less than another, the other's meaning has
  strictly fewer bearers. Containment gives fewer or equal; the lesser sign
  bears its own meaning and not the greater one, which makes it strict.
- **Round trip.** From a sign's meaning to its bearers to what they all pass
  through gives the same meaning back. Every bearer passes through at least
  that much, and the sign itself is a bearer.

Three claims can fail, and each does somewhere:

| Claim | Holds in | Fails in |
|---|---|---|
| Meaning is flat: no sign means less than another | `minimal_model`, every pure circuit surveyed | `lead_in_model` |
| The closure means the most | `lead_in_model`, every lead-in structure surveyed | `minimal_model` |
| Meaning less implies sharing a context | every structure built here | `separating_model`, at closure and `echo` |

The third depends on reading `log-derives` as reachability under `turn`, which
is this note's reading (section 5).

## 4. What the survey observed

OBSERVED over every structure of at most six signs in which each sign is the
closure turned some number of times: 21 shapes, a tail leading into a circuit.

| Tail before the circuit | Circuit sizes allowed | Circuit sizes rejected |
|---|---|---|
| 0 (closure on the circuit) | 3, 5 | 1, 2, 4, 6 |
| 1 | 3, 4, 5 | 1, 2 |
| 2 | 3, 4 | 1, 2 |
| 3 | 3 | 1, 2 |
| 4, 5 | none within six signs | 1, 2 |

- **Two kinds pass.** With the closure on the circuit, meaning is flat and
  `same-conclusion` never separates from `interderivable`, because `turn` is
  one-to-one on a circuit. With the closure leading in, the closure means the
  most, and exactly one pair separates the two relations: the last sign before
  the circuit and the last sign of the circuit, which turn into the same sign.
- **Two turns never return** in any allowed structure, and no circuit of one
  or two signs is allowed.
- **A rejection is a rejection under every choice of relations.** `advances`
  and `returns` here are the least the axioms force, and adding pairs to
  either can only break a close or the strength order. Tests confirm that
  enlarging `derives` to every pair, or shrinking `returns` to the forced
  pairs, changes no verdict.
- **Three is still not forced.** A pure circuit of five signs passes, because
  `ax-triangle` asks that three turns *return*, which is a relation and not
  identity. GC-3 stands as written.

## 5. What this does not establish

- [OPEN] **Whether either clause is an axiom.** Both were given as guesses.
  They are held here, outside the byte-bound source.
- [OPEN] **GC-2 gets harder, not easier.** Under lead-in the closure is formed
  by nothing and every sign derives from it. `L0_triangle.hm` distinguishes
  the closure from `hypermath`'s ground by saying ground is the base `apply`
  generates from while the closure is where turning stops making a
  difference. Under lead-in the closure is a base that `turn` generates from.
- [OPEN] **`ax-closure-self` under this reading.** The clause still holds as a
  relation: `matter` returns to the closure. The commentary beside it calls
  the closure a fixed point that a turn returns to itself.
  `P0_shadow_ground.hm` GC-P0-4 already asks whether a one-step return was
  intended. This note does not answer it.
- [OPEN] **Two canonical structures would lose their standing.**
  `collapsed_model`, the central object of `P0_shadow_ground.hm`, fails
  `cl-lead-in`. `separating_model`, Section V's witness, fails `cl-formed`;
  the lead-in structure witnesses the same strictness without it.
- [OPEN] **Where meaning sits among the three relations.** Meaning-less is a
  strict order and the three relations are symmetric, so it is not a fourth
  link of one chain. It implies `shares-context` under the reachability
  reading. No implication to or from `same-conclusion` or `interderivable` is
  claimed. Calling it the fourth rung of a filtration is the seed's proposal.
- [FRAME] **`log-derives` read as reachability.** Section II says x “is
  reachable as a derivation from” y. Built structures read that as reachable
  by turning. The canonical structures enter `derives` by hand and do not
  follow this reading.
- [OPEN] **One former.** `turn` is the only operation. With it alone, the
  signs of the circuit all mean the same thing. Whether further formers are
  wanted is not explored.
- [OPEN] **Size.** Nothing is claimed beyond six signs.

## 6. Executable results and native boundary

`experiments/lead_in.py` and `tests/test_lead_in.py` are additive outside
`src/`. The experiment imports the native package and uses its checkers; the
native package does not import the experiment, and a test asserts that. The
thirteen files bound by `validation/source-manifest.json` are unchanged.

```console
python -m pytest
python -m ruff check experiments/lead_in.py tests/test_lead_in.py
python -m experiments.lead_in
```

The first run is recorded in `validation/lead_in/`. Nothing in the hub's Lean
port of this field, or in its parity vectors, was changed; both mirror the
canonical structures only.

## Legend

Structural terms and their nearest classical cross-references, with
approximate dates. The match is loose in every row.

| Here | Classical cross-reference |
|---|---|
| a tail leading into a circuit | the orbit of a point under a function on a finite set, the “rho” shape (Pollard, 1975) |
| `cl-formed` | a structure generated by one element; “no junk” in initial-algebra semantics (1970s) |
| `cl-lead-in` | a point with no predecessor, a “Garden of Eden” (Moore, 1962) |
| meaning as forward reach | a reachability set; a consequence set (Tarski's consequence operator, 1930) |
| means less | proper inclusion of reachability sets |
| bearers, inversion | the inverse relation of comprehension and extension (Port-Royal Logic, 1662); a polarity between two families of sets (Birkhoff, 1940) |
