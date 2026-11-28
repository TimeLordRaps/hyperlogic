"""[FRAME] The closure leading into the circuit, and meaning as forward reach.

Every structure built here has each sign equal to the closure turned some
number of times. Its three relations are computed from `turn` by the rules in
`formed_model`; none is entered by hand. The package's own checkers decide
whether a structure satisfies the four axioms and the three closes.

Nothing here changes `L0_triangle.hm`, its axioms, or the graduation status of
the layer. The two clauses below are candidates, not axioms.
Run from the checkout with python -m experiments.lead_in.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from hyperlogic.models import CLOSURE, MATTER, READING
from hyperlogic.relations import (
    check_closes,
    interderivable,
    same_conclusion,
    shares_context,
    strength_order_holds,
)
from hyperlogic.triangle import (
    SignModel,
    Status,
    Verdict,
    check_axioms,
    circuit,
    two_turn_return,
)

SHAPE = "shape"

Pair = tuple[str, str]


def _held(verdict: Verdict) -> bool:
    return verdict.status is Status.HOLDS_IN_MODEL


def formed_model(
    tail: int, cycle: int, names: tuple[str, ...] | None = None, name: str | None = None,
) -> SignModel:
    """The structure whose signs are the closure turned 0 .. tail + cycle - 1 times.

    The last sign turns back to the sign `tail` turns from the closure. So
    `tail == 0` puts the closure on the circuit, and `tail >= 1` leaves the
    closure (and `tail - 1` further signs) leading into a circuit of `cycle`
    signs that never turns back into them.

    The relations are computed, not chosen:

    - `advances` is the least relation `ax-advance` forces: (turn(x), x).
    - `derives` is reachability: x derives from y when turning y zero or more
      times gives x. This reads the Section II comment on `log-derives`
      literally and is this module's reading, not the source's.
    - `returns` is the least relation `ax-triangle` and `ax-closure-self`
      force, together with (x, x) for every sign.
    """
    if type(tail) is not int or type(cycle) is not int or tail < 0 or cycle < 1:
        raise ValueError("tail must be a nonnegative integer and cycle a positive one")
    count = tail + cycle
    if names is None:
        names = (CLOSURE,) + tuple(f"turn-{index}" for index in range(1, count))
    if type(names) is not tuple or len(names) != count or names[0] != CLOSURE:
        raise ValueError("supply one name per sign, the closure first")
    turn = {names[index]: names[index + 1] for index in range(count - 1)}
    turn[names[-1]] = names[tail]

    def run(sign: str) -> tuple[str, ...]:
        seen = [sign]
        while turn[seen[-1]] not in seen:
            seen.append(turn[seen[-1]])
        return tuple(seen)

    def turned(sign: str, times: int) -> str:
        for _ in range(times):
            sign = turn[sign]
        return sign

    advances = frozenset((turn[sign], sign) for sign in names)
    derives = frozenset((reached, start) for start in names for reached in run(start))
    returns = frozenset(
        {(sign, sign) for sign in names}
        | {(turned(sign, 3), sign) for sign in names}
        | {(turn[CLOSURE], CLOSURE)}
    )
    return SignModel(
        name or f"formed-tail-{tail}-circuit-{cycle}", names, CLOSURE,
        tuple(turn.items()), advances, derives, returns,
    )


def lead_in_model() -> SignModel:
    """The smallest structure in which the closure leads into the circuit.

    closure -> matter -> reading -> shape -> matter. The circuit is the three
    signs matter, reading and shape; the closure turns into it and no sign
    turns back into the closure. Keeping turn(closure) = matter matches the
    canonical structures; which register the closure enters at is a naming
    choice and changes no result below.
    """
    return formed_model(1, 3, (CLOSURE, MATTER, READING, SHAPE), "lead-in")


# ---------------------------------------------------------------------------
# The two candidate clauses, stated on `turn` and again in relation language.
# ---------------------------------------------------------------------------


def cl_formed(model: SignModel) -> Verdict:
    """Every sign is the closure turned some number of times."""
    formed = circuit(model, model.closure)
    for sign in model.signs:
        if sign not in formed:
            return Verdict(
                "cl-formed", Status.FAILS_IN_MODEL, (sign,),
                "no number of turns of the closure gives this sign",
            )
    return Verdict("cl-formed", Status.HOLDS_IN_MODEL)


def cl_lead_in(model: SignModel) -> Verdict:
    """No sign turns back into the closure."""
    for sign in model.signs:
        if model.turn(sign) == model.closure:
            return Verdict(
                "cl-lead-in", Status.FAILS_IN_MODEL, (sign,),
                "this sign turns back into the closure",
            )
    return Verdict("cl-lead-in", Status.HOLDS_IN_MODEL)


def cl_formed_as_derives(model: SignModel) -> Verdict:
    """`log-derives(x, closure)` for every sign x.

    The spelling `L0_triangle.hm` could carry, since Section I has no numbers
    to count turns with. It strengthens `ax-stay`, which says the same only of
    signs that are the turn of something.
    """
    for sign in model.signs:
        if (sign, model.closure) not in model.derives:
            return Verdict(
                "cl-formed-as-derives", Status.FAILS_IN_MODEL, (sign,),
                "this sign is not derivable from the closure",
            )
    return Verdict("cl-formed-as-derives", Status.HOLDS_IN_MODEL)


def cl_lead_in_as_derives(model: SignModel) -> Verdict:
    """`not log-derives(closure, turn(x))` for every sign x."""
    for sign in model.signs:
        if (model.closure, model.turn(sign)) in model.derives:
            return Verdict(
                "cl-lead-in-as-derives", Status.FAILS_IN_MODEL, (sign,),
                "the closure is derivable from this sign's turn",
            )
    return Verdict("cl-lead-in-as-derives", Status.HOLDS_IN_MODEL)


def failed_checks(model: SignModel) -> tuple[str, ...]:
    """Which of the four axioms, three closes and the strength order fail."""
    verdicts = check_axioms(model) + check_closes(model) + (strength_order_holds(model),)
    return tuple(verdict.claim for verdict in verdicts if not _held(verdict))


def is_lead_in(model: SignModel) -> bool:
    """All existing checks hold, every sign is formed, and none turns into the closure."""
    return not failed_checks(model) and _held(cl_formed(model)) and _held(cl_lead_in(model))


# ---------------------------------------------------------------------------
# Meaning: what a sign's turning passes through.
# ---------------------------------------------------------------------------


def meaning(model: SignModel, sign: str) -> frozenset[str]:
    """Every sign that turning `sign` passes through, itself included."""
    return frozenset(circuit(model, sign))


def means_less(model: SignModel, left: str, right: str) -> bool:
    """`left` passes through strictly fewer signs than `right`, all of them shared."""
    return meaning(model, left) < meaning(model, right)


def bearers(model: SignModel, content: frozenset[str]) -> frozenset[str]:
    """Every sign that can have `content`: those whose meaning contains it."""
    for sign in content:
        if sign not in model.signs:
            raise KeyError(f"{sign!r} is not a sign of this model")
    return frozenset(sign for sign in model.signs if content <= meaning(model, sign))


def shared_meaning(model: SignModel, signs: frozenset[str]) -> frozenset[str]:
    """What every one of `signs` passes through."""
    if not signs:
        raise ValueError("a shared meaning needs at least one sign")
    return frozenset.intersection(*(meaning(model, sign) for sign in signs))


def meaning_is_flat(model: SignModel) -> Verdict:
    """No sign means less than another."""
    for left in model.signs:
        for right in model.signs:
            if means_less(model, left, right):
                return Verdict(
                    "meaning-is-flat", Status.FAILS_IN_MODEL, (left, right),
                    "the first sign means strictly less than the second",
                )
    return Verdict("meaning-is-flat", Status.HOLDS_IN_MODEL)


def closure_means_most(model: SignModel) -> Verdict:
    """Every other sign means strictly less than the closure."""
    for sign in model.signs:
        if sign != model.closure and not means_less(model, sign, model.closure):
            return Verdict(
                "closure-means-most", Status.FAILS_IN_MODEL, (sign,),
                "this sign does not mean strictly less than the closure",
            )
    return Verdict("closure-means-most", Status.HOLDS_IN_MODEL)


def means_less_shares_context(model: SignModel) -> Verdict:
    """A sign that means less than another shares a context with it."""
    for left in model.signs:
        for right in model.signs:
            if means_less(model, left, right) and not shares_context(model, left, right):
                return Verdict(
                    "means-less-shares-context", Status.FAILS_IN_MODEL, (left, right),
                    "the first sign means less than the second without sharing a context",
                )
    return Verdict("means-less-shares-context", Status.HOLDS_IN_MODEL)


def separating_pairs(model: SignModel) -> tuple[Pair, ...]:
    """Distinct signs with the same conclusion that are not interderivable."""
    return tuple(
        (left, right)
        for index, left in enumerate(model.signs)
        for right in model.signs[index + 1:]
        if same_conclusion(model, left, right) and not interderivable(model, left, right)
    )


# ---------------------------------------------------------------------------
# Every formed structure up to a size.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Shape:
    """One formed structure and what the checkers say of it."""

    tail: int
    cycle: int
    rejected_by: tuple[str, ...]
    separating: tuple[Pair, ...]
    means_less_pairs: int
    two_turn_returns: bool

    @property
    def allowed(self) -> bool:
        return not self.rejected_by

    @property
    def closure_on_circuit(self) -> bool:
        return self.tail == 0


def survey(max_signs: int = 6) -> tuple[Shape, ...]:
    """Check every formed structure of at most `max_signs` signs."""
    if type(max_signs) is not int or not 1 <= max_signs <= 12:
        raise ValueError("max_signs must be an integer from 1 to 12")
    shapes = []
    for count in range(1, max_signs + 1):
        for tail in range(count):
            model = formed_model(tail, count - tail)
            less = sum(
                means_less(model, left, right) for left in model.signs for right in model.signs
            )
            shapes.append(Shape(
                tail, count - tail, failed_checks(model), separating_pairs(model), less,
                _held(two_turn_return(model)),
            ))
    return tuple(shapes)


def main() -> None:
    model = lead_in_model()
    print(json.dumps({
        "classification": "FRAME",
        "lead_in": {
            "turn": {sign: model.turn(sign) for sign in model.signs},
            "failed_checks": failed_checks(model),
            "cl_formed": cl_formed(model).status.value,
            "cl_lead_in": cl_lead_in(model).status.value,
            "meaning": {sign: sorted(meaning(model, sign)) for sign in model.signs},
            "separating_pairs": separating_pairs(model),
            "two_turn_return": two_turn_return(model).status.value,
        },
        "survey_max_signs": 6,
        "survey": [
            {
                "tail": shape.tail, "circuit": shape.cycle, "allowed": shape.allowed,
                "rejected_by": shape.rejected_by, "separating_pairs": len(shape.separating),
                "means_less_pairs": shape.means_less_pairs,
            }
            for shape in survey(6)
        ],
        "not_established": [
            "that either candidate clause is an axiom of L0_triangle.hm",
            "any result for structures of more than six signs",
            "that meaning as forward reach is the fourth rung of a filtration",
        ],
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
