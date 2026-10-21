"""[FRAME] Finite explanatory supports; no native or empirical causation claim.

Bits select analyst-declared ground units. False means a stipulated negative
outcome; None means an unknown outcome, never an impossible intervention.
Run from the checkout with python -m experiments.reason_plurality.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Table:
    grounds: tuple[str, ...]
    outcomes: tuple[bool | None, ...]
    actual: int

    def __post_init__(self) -> None:
        if (not isinstance(self.grounds, tuple) or len(self.grounds) > 8
                or any(not isinstance(g, str) or not g for g in self.grounds)
                or len(set(self.grounds)) != len(self.grounds)):
            raise ValueError("use at most eight distinct nonempty ground tokens")
        size = 1 << len(self.grounds)
        if (not isinstance(self.outcomes, tuple) or len(self.outcomes) != size
                or any(v is not None and type(v) is not bool for v in self.outcomes)):
            raise ValueError("supply one Boolean or unknown outcome for every subset")
        if type(self.actual) is not int or not 0 <= self.actual < size:
            raise ValueError("actual context must be an in-range integer mask")


@dataclass(frozen=True)
class Analysis:
    actual_outcome: bool | None
    plurality: str
    minimal_supports: tuple[frozenset[str], ...] = ()
    necessary: frozenset[str] = frozenset()
    unknown_removals: frozenset[str] = frozenset()


def _subsets(mask: int) -> tuple[int, ...]:
    return tuple(candidate for candidate in range(mask + 1) if candidate & mask == candidate)


def analyze(table: Table) -> Analysis:
    """Check joint-support plurality and one-ground removal separately."""
    actual = table.outcomes[table.actual]
    if actual is not True:
        return Analysis(actual, "NOT_APPLICABLE" if actual is False else "UNKNOWN")
    contexts = _subsets(table.actual)
    small = [table.outcomes[m] for m in contexts if m.bit_count() < 2]
    if any(value is True for value in small):
        plurality = "FAILS_IN_FRAME"
    elif any(value is None for value in small):
        plurality = "UNKNOWN"
    else:
        plurality = "HOLDS_IN_FRAME"
    minimal = []
    for mask in contexts:
        if table.outcomes[mask] is True and all(
            table.outcomes[sub] is False for sub in _subsets(mask) if sub != mask
        ):
            minimal.append(frozenset(g for i, g in enumerate(table.grounds) if mask & (1 << i)))
    necessary, unresolved = set(), set()
    for i, ground in enumerate(table.grounds):
        if table.actual & (1 << i):
            removed = table.outcomes[table.actual & ~(1 << i)]
            if removed is False:
                necessary.add(ground)
            elif removed is None:
                unresolved.add(ground)
    return Analysis(actual, plurality, tuple(minimal), frozenset(necessary), frozenset(unresolved))


def report() -> dict:
    examples = {
        "one_ground": Table(("a",), (False, True), 1),
        "joint_pair": Table(("a", "b"), (False, False, False, True), 3),
        "alternative_singles": Table(("a", "b"), (False, True, True, True), 3),
        "alternative_pairs": Table(("a", "b", "c", "d"), tuple(
            (bool(m & 1) and bool(m & 2)) or (bool(m & 4) and bool(m & 8))
            for m in range(16)
        ), 15),
        "unknown_counterfactual": Table(("a", "b"), (False, None, False, True), 3),
        "nonmonotone": Table(("a", "b"), (True, False, False, True), 3),
    }
    cases = {}
    for name, table in examples.items():
        result = analyze(table)
        cases[name] = {
            "grounds": table.grounds, "outcomes_by_mask": table.outcomes,
            "actual_mask": table.actual, "plurality": result.plurality,
            "confirmed_minimal_supports": [sorted(s) for s in result.minimal_supports],
            "individually_necessary_at_actual": sorted(result.necessary),
            "unknown_removals": sorted(result.unknown_removals),
        }
    counts = {"tables": 0, "HOLDS_IN_FRAME": 0, "FAILS_IN_FRAME": 0, "NOT_APPLICABLE": 0}
    for n in range(4):
        for outcomes in product((False, True), repeat=1 << n):
            result = analyze(Table(tuple(f"r{i}" for i in range(n)), outcomes, (1 << n) - 1))
            counts["tables"] += 1
            counts[result.plurality] += 1
    return {
        "classification": "FRAME",
        "claim": "At least two grounds in every sufficient subcontext of the actual context.",
        "native_derivation": "NOT_ESTABLISHED",
        "universal_existence_claim": "UNKNOWN",
        "unrestricted_frame_implication": "REFUTED_BY_ONE_GROUND_COUNTERMODEL",
        "census_scope": "All Boolean tables on zero through three ground tokens; all-active actual context.",
        "census": counts,
        "examples": cases,
        "assumptions": [
            "Counted tokens denote distinct ground units; this is not inferred from names.",
            "All subset interventions are meaningful within a fixed background and rule.",
            "Unknown outcomes are not false; impossible interventions are outside this frame.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
