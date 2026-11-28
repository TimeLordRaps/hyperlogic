"""Tests for the closure leading into the circuit, and for meaning as forward reach.

Every structure here is built by `formed_model`, whose relations are computed
from `turn`, and is judged by the package's own checkers. Two tests are marked
as consequences of the definitions: they guard the implementation and cannot
fail for a correct one.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import pytest

from experiments.lead_in import (
    SHAPE,
    bearers,
    cl_formed,
    cl_formed_as_derives,
    cl_lead_in,
    cl_lead_in_as_derives,
    closure_means_most,
    failed_checks,
    formed_model,
    is_lead_in,
    lead_in_model,
    main,
    meaning,
    meaning_is_flat,
    means_less,
    means_less_shares_context,
    separating_pairs,
    shared_meaning,
    survey,
)
from hyperlogic.models import (
    CLOSURE,
    ECHO,
    MATTER,
    READING,
    collapsed_model,
    minimal_model,
    separating_model,
)
from hyperlogic.relations import interderivable, same_conclusion
from hyperlogic.triangle import (
    Status,
    check_derives,
    refuted_by,
    two_turn_return,
    universal_one_turn_return,
)

HOLDS = Status.HOLDS_IN_MODEL
FAILS = Status.FAILS_IN_MODEL

CIRCUIT = frozenset({MATTER, READING, SHAPE})
EVERYTHING = CIRCUIT | {CLOSURE}


def _formed_models(max_signs: int = 6):
    return [
        formed_model(tail, count - tail)
        for count in range(1, max_signs + 1)
        for tail in range(count)
    ]


def test_the_lead_in_structure_passes_every_existing_check():
    model = lead_in_model()
    assert {sign: model.turn(sign) for sign in model.signs} == {
        CLOSURE: MATTER, MATTER: READING, READING: SHAPE, SHAPE: MATTER,
    }
    assert failed_checks(model) == ()
    assert all(verdict.status is HOLDS for verdict in check_derives(model))
    assert is_lead_in(model)


def test_every_sign_is_formed_and_none_turns_back_into_the_closure():
    model = lead_in_model()
    for clause in (cl_formed, cl_lead_in, cl_formed_as_derives, cl_lead_in_as_derives):
        assert clause(model).status is HOLDS


def test_two_turns_still_do_not_return():
    model = lead_in_model()
    verdict = two_turn_return(model)
    assert verdict.status is FAILS
    assert refuted_by("two turns suffice for a circuit", verdict, model).startswith("REFUTED")
    assert universal_one_turn_return(model).status is FAILS


def test_three_turns_of_the_closure_give_a_shape_that_is_not_the_closure():
    model = lead_in_model()
    assert model.turn_n(CLOSURE, 3) == SHAPE
    assert (SHAPE, CLOSURE) in model.returns
    assert (CLOSURE, SHAPE) not in model.returns


def test_the_two_relations_separate_without_an_unformed_sign():
    model = lead_in_model()
    assert separating_pairs(model) == ((CLOSURE, SHAPE),)
    assert same_conclusion(model, CLOSURE, SHAPE)
    assert not interderivable(model, CLOSURE, SHAPE)
    # The canonical witness needs a sign that nothing forms.
    unformed = cl_formed(separating_model())
    assert unformed.status is FAILS and unformed.witness == (ECHO,)


def test_the_candidate_clauses_sort_the_canonical_structures():
    minimal, collapsed, separating = minimal_model(), collapsed_model(), separating_model()
    assert cl_formed(minimal).status is HOLDS
    assert cl_lead_in(minimal).witness == (READING,)
    assert cl_formed(collapsed).status is HOLDS
    assert cl_lead_in(collapsed).witness == (CLOSURE,)
    assert cl_formed(separating).witness == (ECHO,)
    for model in (minimal, collapsed, separating, lead_in_model()):
        assert cl_formed(model).status is cl_formed_as_derives(model).status
        assert cl_lead_in(model).status is cl_lead_in_as_derives(model).status
        assert is_lead_in(model) is (model.name == "lead-in")


def test_the_closure_means_the_most_and_the_circuit_means_one_thing():
    model = lead_in_model()
    assert meaning(model, CLOSURE) == EVERYTHING
    for sign in CIRCUIT:
        assert meaning(model, sign) == CIRCUIT
        assert means_less(model, sign, CLOSURE)
        assert not means_less(model, CLOSURE, sign)
    assert closure_means_most(model).status is HOLDS
    assert meaning_is_flat(model).status is FAILS


def test_meaning_is_flat_when_the_closure_is_on_the_circuit():
    model = minimal_model()
    assert meaning_is_flat(model).status is HOLDS
    assert closure_means_most(model).status is FAILS
    assert separating_pairs(model) == ()


def test_the_larger_meaning_has_fewer_bearers():
    model = lead_in_model()
    assert bearers(model, CIRCUIT) == EVERYTHING
    assert bearers(model, EVERYTHING) == {CLOSURE}
    assert shared_meaning(model, bearers(model, CIRCUIT)) == CIRCUIT
    assert shared_meaning(model, bearers(model, EVERYTHING)) == EVERYTHING
    with pytest.raises(KeyError):
        bearers(model, frozenset({ECHO}))
    with pytest.raises(ValueError):
        shared_meaning(model, frozenset())


def test_inversion_and_round_trip_follow_from_the_definitions():
    """A consequence of the definitions, kept as a guard on the implementation."""
    for model in _formed_models() + [minimal_model(), separating_model(), collapsed_model()]:
        for sign in model.signs:
            content = meaning(model, sign)
            assert shared_meaning(model, bearers(model, content)) == content
            for other in model.signs:
                if means_less(model, sign, other):
                    assert bearers(model, meaning(model, other)) < bearers(model, content)
                    assert not means_less(model, other, sign)
        assert not any(means_less(model, sign, sign) for sign in model.signs)


def test_meaning_less_needs_a_shared_context_when_derives_is_reachability():
    for model in _formed_models():
        assert means_less_shares_context(model).status is HOLDS
    # With relations entered by hand the link can fail, and it does here.
    verdict = means_less_shares_context(separating_model())
    assert verdict.status is FAILS and verdict.witness == (CLOSURE, ECHO)


def test_the_survey_finds_two_kinds_and_no_two_step_circuit():
    shapes = survey(6)
    assert len(shapes) == 21
    allowed = {(shape.tail, shape.cycle) for shape in shapes if shape.allowed}
    assert allowed == {(0, 3), (1, 3), (0, 5), (1, 4), (2, 3), (1, 5), (2, 4), (3, 3)}
    for shape in shapes:
        if shape.cycle in (1, 2):
            assert not shape.allowed
        if not shape.allowed:
            continue
        assert not shape.two_turn_returns
        model = formed_model(shape.tail, shape.cycle)
        if shape.closure_on_circuit:
            assert shape.means_less_pairs == 0 and shape.separating == ()
            assert meaning_is_flat(model).status is HOLDS
            assert cl_lead_in(model).status is FAILS
        else:
            assert len(shape.separating) == 1
            assert closure_means_most(model).status is HOLDS
            assert is_lead_in(model)


def test_no_rejection_is_caused_by_a_chosen_relation():
    """Rejections come from the pairs the axioms force, not from the two readings.

    `derives` may be as large as possible, and `returns` may drop every pair
    the axioms do not force, without changing which checks fail. Adding pairs to
    `advances` or `returns` can only break a close, so a shape rejected here is
    rejected under every choice of the three relations.
    """
    for model in _formed_models():
        everything = frozenset((left, right) for left in model.signs for right in model.signs)
        forced = frozenset(
            {(model.turn_n(sign, 3), sign) for sign in model.signs}
            | {(model.turn(CLOSURE), CLOSURE)}
        )
        assert forced <= model.returns
        assert failed_checks(replace(model, derives=everything)) == failed_checks(model)
        assert failed_checks(replace(model, returns=forced)) == failed_checks(model)


def test_formed_model_rejects_malformed_requests():
    for tail, cycle in ((-1, 3), (0, 0), (1.0, 3), (True, 3)):
        with pytest.raises(ValueError):
            formed_model(tail, cycle)
    with pytest.raises(ValueError):
        formed_model(1, 3, (MATTER, CLOSURE, READING, SHAPE))
    with pytest.raises(ValueError):
        formed_model(1, 3, (CLOSURE, MATTER))
    with pytest.raises(ValueError):
        survey(0)


def test_the_native_package_does_not_import_the_experiment():
    package = Path(__file__).resolve().parents[1] / "src" / "hyperlogic"
    for source in sorted(package.glob("*.py")):
        assert "experiments" not in source.read_text(encoding="utf-8"), source.name


def test_the_report_is_frame_and_names_what_it_does_not_establish(capsys):
    main()
    report = json.loads(capsys.readouterr().out)
    assert report["classification"] == "FRAME"
    assert report["lead_in"]["failed_checks"] == []
    assert report["lead_in"]["two_turn_return"] == "FAILS_IN_MODEL"
    assert len(report["survey"]) == 21
    assert len(report["not_established"]) == 3
