import pytest

from regex_check import INVALID, VALID, is_valid


@pytest.mark.parametrize("value", VALID)
def test_valid(value):
    assert is_valid(value)


@pytest.mark.parametrize("value", INVALID)
def test_invalid(value):
    assert not is_valid(value)
