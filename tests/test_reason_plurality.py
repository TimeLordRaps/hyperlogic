"""Counterexamples and independent finite oracles for explanatory plurality."""

from itertools import combinations, product

import pytest

from experiments.reason_plurality import Table, analyze


def subsets(items):
    return [frozenset(part) for size in range(len(items) + 1)
            for part in combinations(items, size)]


def test_one_ground_is_a_countermodel_even_without_spontaneous_outcome():
    result = analyze(Table(("a",), (False, True), 1))
    assert result.plurality == "FAILS_IN_FRAME"
    assert result.minimal_supports == (frozenset({"a"}),)
    assert result.necessary == frozenset({"a"})


def test_conjunction_requires_two_but_disjunction_has_two_alternatives():
    together = analyze(Table(("a", "b"), (False, False, False, True), 3))
    either = analyze(Table(("a", "b"), (False, True, True, True), 3))
    assert together.plurality == "HOLDS_IN_FRAME"
    assert together.necessary == frozenset({"a", "b"})
    assert either.plurality == "FAILS_IN_FRAME"
    assert either.necessary == frozenset()
    assert set(either.minimal_supports) == {frozenset({"a"}), frozenset({"b"})}


def test_alternative_pairs_need_two_jointly_but_none_individually():
    values = tuple((bool(m & 1) and bool(m & 2)) or
                   (bool(m & 4) and bool(m & 8)) for m in range(16))
    result = analyze(Table(("a", "b", "c", "d"), values, 15))
    assert result.plurality == "HOLDS_IN_FRAME"
    assert result.necessary == frozenset()
    assert set(result.minimal_supports) == {frozenset({"a", "b"}),
                                           frozenset({"c", "d"})}


def test_unknown_counterfactual_is_not_a_negative_outcome():
    result = analyze(Table(("a", "b"), (False, None, False, True), 3))
    assert result.plurality == "UNKNOWN"
    assert result.necessary == frozenset({"a"})
    assert result.unknown_removals == frozenset({"b"})
    assert result.minimal_supports == ()


def test_absent_or_unknown_actual_outcome_is_not_vacuous_success():
    assert analyze(Table(("a",), (False, False), 1)).plurality == "NOT_APPLICABLE"
    assert analyze(Table(("a",), (False, None), 1)).plurality == "UNKNOWN"


def test_nonmonotone_context_separates_actual_necessity_from_minimum_support():
    result = analyze(Table(("a", "b"), (True, False, False, True), 3))
    assert result.necessary == frozenset({"a", "b"})
    assert result.minimal_supports == (frozenset(),)
    assert result.plurality == "FAILS_IN_FRAME"


def test_only_subsets_of_actual_context_are_counted():
    result = analyze(Table(("a", "b", "unused"),
                           (False, False, False, True, True, True, True, True), 3))
    assert result.plurality == "HOLDS_IN_FRAME"
    assert result.necessary == frozenset({"a", "b"})


@pytest.mark.parametrize("args", [
    (("same", "same"), (False,) * 4, 3),
    (("a",), (False, 1), 1),
    (("a",), (False, True), True),
    (("a",), (False,), 1),
    (("a",), (False, True), 2),
    (tuple(str(i) for i in range(9)), (False,) * 512, 0),
])
def test_malformed_frames_are_rejected(args):
    with pytest.raises(ValueError):
        Table(*args)


def test_exhaustive_complete_tables_match_independent_set_oracle():
    checked = 0
    for n in range(4):
        names = tuple(f"r{i}" for i in range(n))
        contexts = subsets(names)
        index = {context: sum(2 ** names.index(r) for r in context) for context in contexts}
        for values in product((False, True), repeat=2 ** n):
            for actual in contexts:
                result = analyze(Table(names, values, index[actual]))
                if not values[index[actual]]:
                    assert result.plurality == "NOT_APPLICABLE"
                else:
                    true_sets = [c for c in contexts if c <= actual and values[index[c]]]
                    minimal = {c for c in true_sets if not any(d < c for d in true_sets)}
                    assert set(result.minimal_supports) == minimal
                    assert result.plurality == ("HOLDS_IN_FRAME" if min(map(len, true_sets)) >= 2
                                                else "FAILS_IN_FRAME")
                    assert result.necessary == frozenset(
                        r for r in actual if not values[index[actual - {r}]]
                    )
                checked += 1
    assert checked == 2122


def test_partial_tables_agree_with_all_boolean_completions():
    for values in product((False, True, None), repeat=4):
        if values[-1] is not True:
            continue
        missing = [i for i, value in enumerate(values) if value is None]
        possible = set()
        for fill in product((False, True), repeat=len(missing)):
            completed = list(values)
            for i, value in zip(missing, fill):
                completed[i] = value
            possible.add("FAILS_IN_FRAME" if any(completed[:3]) else "HOLDS_IN_FRAME")
        expected = next(iter(possible)) if len(possible) == 1 else "UNKNOWN"
        assert analyze(Table(("a", "b"), values, 3)).plurality == expected


def test_monotone_supports_contain_every_actually_necessary_ground():
    for n in range(4):
        names = tuple(f"r{i}" for i in range(n))
        contexts = subsets(names)
        for assignment in product((False, True), repeat=len(contexts)):
            truth = dict(zip(contexts, assignment))
            if not truth[frozenset(names)]:
                continue
            if any(truth[a] and not truth[b] for a in contexts for b in contexts if a <= b):
                continue
            necessary = {r for r in names if not truth[frozenset(names) - {r}]}
            assert all(necessary <= support for support in contexts if truth[support])


def test_bundling_two_units_preserves_only_selected_observations_not_interventions():
    split = Table(("a", "b"), (False, False, False, True), 3)
    bundled = Table(("pair",), (False, True), 1)
    assert split.outcomes[0] == bundled.outcomes[0]
    assert split.outcomes[3] == bundled.outcomes[1]
    assert analyze(split).plurality == "HOLDS_IN_FRAME"
    assert analyze(bundled).plurality == "FAILS_IN_FRAME"
    # The bundle has no context for removing a while retaining b or vice versa.
    # Equality at empty/full contexts does not establish frame equivalence.


def test_renaming_distinct_ground_units_preserves_cardinality():
    outcomes = (False, False, False, True)
    first = analyze(Table(("a", "b"), outcomes, 3))
    renamed = analyze(Table(("material", "permission"), outcomes, 3))
    assert first.plurality == renamed.plurality
    assert sorted(map(len, first.minimal_supports)) == sorted(map(len, renamed.minimal_supports))
