"""CupTest - warm-up unit tests for Cup."""

import pytest

from Cup import Cup


def test_new_cup_is_empty():
    assert Cup().is_empty()


def test_fill_adds_amount():
    cup = Cup(12)
    assert cup.fill(8) == 8


def test_drink_removes_amount():
    cup = Cup(12)
    cup.fill(8)
    assert cup.drink(3) == 5


def test_overfill_raises():
    with pytest.raises(ValueError):
        Cup(12).fill(13)


def test_drink_more_than_available_raises():
    with pytest.raises(ValueError):
        Cup(12).drink(1)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
