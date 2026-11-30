import pytest

from bad_code.legacy import calc
from bad_code.refactored import calc_total, forecast

DEALS = [
    {"stage": "won", "amount": 2_000_000, "probability": 100, "manager": "anna"},
    {"stage": "won", "amount": 500, "probability": 100, "manager": "oleg"},
    {"stage": "negotiation", "amount": 1_500_000, "probability": 50, "manager": "anna"},
    {"stage": "proposal", "amount": 10_000, "probability": 30},
    {"stage": "lost", "amount": 9, "probability": 0, "manager": "oleg"},
    {"stage": "lead", "amount": 9, "probability": 0},
]


@pytest.mark.parametrize("manager", [None, "anna", "oleg", "nobody"])
def test_same_behaviour(manager):
    total, stages, managers = calc(DEALS, manager)
    got = forecast(DEALS, manager)
    assert got.total == pytest.approx(total)
    assert got.by_stage == stages
    assert got.by_manager == pytest.approx(managers)


def test_forecast_values():
    got = forecast(DEALS)
    assert got.total == pytest.approx(calc_total(DEALS))
    assert got.by_stage["won"] == 2
    assert set(got.by_manager) == {"anna", "oleg", "-"}
