# Reasoning parity: must there be at least two reasons?

**2026-09-28 — research draft.** USER-STATED seed: “There are reasons for
everything, not a single reason, reasons.” [HYPER] The proposed universal
claim is that each existing thing requires at least two distinct explanatory
grounds. “Reasoning parity” is retained as the proposal's name; no balancing,
evenness, or pairing law is assumed by the word parity.

The strongest result currently available is conditional: two individually
necessary grounds force joint plurality in a monotone counterfactual frame.
The converse fails. Bare existence and “everything has a reason” do not
force plurality in an unrestricted reason relation. Those results concern
the explicit frames below; the universal existence thesis remains [OPEN].

## 1. What is counted?

A reason may mean a productive cause, an enabling condition, a logical
premise, a purpose, an interpretation, or a background rule. These are
different roles. A statement that combines two roles does not automatically
identify two independent causes. Each application must name the question
being explained, the scope of existence or outcome, the background held
fixed, the unit of counting, and what would defeat the explanation.

[FRAME] Here a **ground unit** is an analyst-declared condition with an
identity that remains stable across the considered interventions. Two
paraphrases of one condition count once. Distinct ground tokens in the
experiment are an input assumption; the program cannot establish that their
referents are distinct, causally independent, or correctly chosen.

Three readings of “two reasons” must be separated:

| Reading | Question | Example in this frame |
|---|---|---|
| Two alternatives | Are there two separate ways to obtain the outcome? | Either `a` or `b` suffices. Each route needs only one unit. |
| At least two jointly | Does every sufficient subcontext require two or more units? | Both `a` and `b` are required together. |
| Two individually necessary now | Would removing either of two units defeat the current outcome? | Removing `a` alone or `b` alone changes the current positive outcome to negative. |

“Tools build tools” supplies a dependency chain. It does not by itself
establish two distinct immediate grounds at every link. Counting the tool,
its maker, the maker's tools, and all background laws needs a rule about
direct versus ancestral reasons and double counting.

## 2. A minimal countermodel to unconditional plurality

[FRAME] Let `X = {a,b,c}` be three objects and let `R ⊆ X × X` mean
“is a reason for” in this deliberately weak frame. Define
`R = {(a,b),(b,c),(c,a)}`. Every object has one reason; no object is its
own reason; all reasons are in `X`. Each has exactly one incoming reason,
so “each has a reason” does not entail “each has at least two.” `R` is not
asserted to be physical causation. Requiring acyclicity would exclude this
model and introduces an additional premise to examine.

An even smaller outcome model is `exists = a`, where `a` is one Boolean
condition. The outcome occurs when `a` is present and does not occur in
the empty context. Thus excluding spontaneous outcomes alone still does
not force a second counted ground. The rule relating `a` to the outcome
is fixed background in this example. Counting that rule too changes the
meaning and scope of “reason”; it is not an objection within the same frame.

These are countermodels to entailment from the stated weak premises. They
are not observations of a thing with only one ultimate reason in reality.

## 3. Counterfactual support frame

[FRAME] Let `G` be a finite set of ground units, `A ⊆ G` the actual active
context, and `f: P(G) → {0,1}` a total stipulated outcome table. `P(G)` is
the set of all subsets of `G`; `1` means the selected outcome occurs and
`0` means it does not. All sets, indices, and Boolean values are
dimensionless. Assume `f(A)=1` when discussing an explanation of a present
outcome. All subset interventions must be meaningful under the same fixed
background and rule. A physically impossible intervention does not count
as an observed negative outcome.

A **sufficient subcontext** is `S ⊆ A` with `f(S)=1`. An
**inclusion-minimal sufficient support** has no proper sufficient subset.
Inclusion-minimal does not mean uniquely smallest. A **necessary unit at
the actual context** is `g ∈ A` with `f(A \ {g})=0`, where `\` denotes set
difference. This is necessity at a specified context, not necessity across
all possible realities.

Define `J₂(A)` to mean every sufficient subcontext has cardinality at least
two; cardinality is the number of counted units, with no physical unit.
For this finite total frame with a present outcome:

`J₂(A)` holds exactly when `f(∅)=0` and `f({g})=0` for every `g ∈ A`.

**Proof.** The only subsets with fewer than two members are the empty set
and the singletons. Excluding precisely those as sufficient establishes
the equivalence. This is a characterization of the obligation, not an
independent explanation of why its premises hold universally.

## 4. A conditional result that survives counterexamples

[FRAME] Call `f` **monotone** when `S ⊆ T` implies `f(S) ≤ f(T)` for
all considered contexts; the inequality orders `0 < 1`. Adding grounds
then cannot destroy an outcome. This is a substantive restriction, not a
law of arbitrary causes or reasons.

**Proposition.** In a monotone total frame with `f(A)=1`, every sufficient
subcontext contains every unit that is individually necessary at `A`.

**Proof.** Let `g` be necessary at `A` and suppose a sufficient `S ⊆ A`
omits `g`. Then `S ⊆ A \ {g}`. Monotonicity and `f(S)=1` imply
`f(A \ {g})=1`, contradicting necessity. Therefore `g ∈ S`.

**Corollary.** If at least two distinct units are individually necessary at
`A`, then `J₂(A)` holds. The proposition does not produce those units: their
necessity, distinctness, and the monotonicity premise require justification.

The reverse implication is false. For
`f = (a AND b) OR (c AND d)` with all four units active, every minimal
sufficient support has two members, but removing any one unit leaves the
other pair sufficient. Thus no unit is individually necessary at that
actual context. `AND` means Boolean conjunction (both conditions), and
`OR` means inclusive disjunction (at least one alternative).

Monotonicity cannot be dropped from the proposition. Set `f(∅)=1`,
`f({a})=f({b})=0`, and `f({a,b})=1`. At `A={a,b}`, each unit is individually
necessary, yet the empty subcontext is sufficient. This is an explicit
nonmonotone counterexample, not an unknown outcome relabelled as false.

## 5. The count depends on the chosen units

[OPEN] If `a AND b` is bundled into one new unit named `pair`, the bundled
model has a one-unit sufficient explanation. The empty and fully active
observations can agree with the two-unit model. However, the bundle has
lost interventions that remove `a` while retaining `b`, or the reverse;
this is not an equivalence of the full counterfactual frames.

A universal two-reason law therefore owes an independently justified rule
for irreducible ground units and a declaration of which transformations
preserve explanatory identity. Merely renaming units preserves counts;
bundling units can change them. Without that distinction the claim can be
made true or false by how its words are grouped.

Another candidate premise is that every existence needs a generative
ground and a constraining ground, and no ground can fill both roles. Two
distinct grounds follow immediately from those assumptions. The burden is
the universality and disjointness of the roles; declaring them solely to
obtain the desired number would restate the conjecture rather than explain it.

## 6. Closing the explanation domain creates another obligation

[FRAME] In a nonempty finite acyclic directed reason graph, some object has
no incoming reason from that graph. Otherwise, repeatedly choosing an
incoming predecessor must revisit a vertex, yielding a directed cycle.
Consequently even “every object has one internal reason,” much less two,
cannot hold together with finiteness, nonemptiness, and acyclicity.

An account can instead allow roots, external grounds, infinite chains, or
cycles. None is selected by this result. In particular an infinite chain
does not establish an additional agent, and a cycle does not prove physical
self-creation. Explaining the whole domain also differs from explaining a
selected outcome while its background law is held fixed.

## 7. Executable results and native boundary

The [experiment](../../experiments/reason_plurality.py) is outside the
packaged native `hyperlogic` implementation. It uses ordinary finite host
mathematics as [FRAME] infrastructure. It does not reinterpret `□`, `~~`,
`=~`, `==`, the L0 ground/L1 relations/L2 operations/L3 ordinatics layers,
or the `turn` triangle. [FORM] No native-ground derivation is claimed.

The existing [collapsed triangle model](../../src/hyperlogic/models.py)
already warns that plurality need not follow from declared axioms alone.
It has no “reason for existence” interpretation; it is an analogous
methodological warning, not a proof about this new relation. Three named
registers are likewise not three independently established reasons.

The [tests](../../tests/test_reason_plurality.py) check single-ground,
joint-pair, alternative-pair, nonmonotone, and unknown-counterfactual cases;
they compare complete tables against a separately written set oracle and
partial tables against every Boolean completion. The complete-table oracle
checks every actual context, including nonconsecutive bit positions:
2,122 table/context pairs for zero through three units. The experiment's census
enumerates **278** complete tables with zero through three units and an
all-active actual context: **139** have an absent outcome, **130** fail
joint plurality, and **9** satisfy it. These are combinatorial counts of
chosen tables, not probabilities about the universe or human explanations.

`None` in the experiment means an unknown outcome for a meaningful
intervention. It never means an impossible intervention. Confirmed minimal
supports require all proper subsets to have known negative outcomes;
unknown subsets prevent promotion. No sampled success establishes a
universal theorem; the prose propositions carry their own assumptions and
proofs, and have not been checked in a proof assistant.

Reproduce from the checkout using its test environment:

```console
python -m experiments.reason_plurality
python -m pytest tests/test_reason_plurality.py
```

The repository configuration supplies verbose streaming and a 30-second
per-test timeout. The recorded run also used a 120-second overall deadline.
The [validation record](../../validation/reason_plurality/receipt.json)
binds results to local file fingerprints. No publication or certification
is implied.

**Next research gate:** select one bounded example and independently justify
its ground units, admissible interventions, fixed background, and outcome
observations. Test whether joint plurality or actual necessity survives a
change of explanatory scale. Promoting the result to every existence still
requires a bridge to the proposed universal domain; that bridge is [OPEN].
