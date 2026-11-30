import pytest

from app.services import forecast, weighted_amount


def test_weighted_amount():
    assert weighted_amount(1000, "won", 10) == 1000
    assert weighted_amount(1000, "lost", 90) == 0
    assert weighted_amount(1000, "proposal", 50) == 300.0


def test_unknown_stage():
    with pytest.raises(ValueError):
        weighted_amount(1, "x", 1)


def test_forecast():
    assert forecast([(1000, "won", 0), (1000, "negotiation", 100), (500, "lost", 100)]) == 1800.0
