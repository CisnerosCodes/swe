# CSCI 4316 Software Engineering I - Fall 2026 - Dr. Young Lee
# In-Class Activity 1: Unit Testing (CupTest warm-up)
# Author: Adrian Cisneros
#
# AI Use Disclosure (per the course syllabus AI Policy):
# Claude (Anthropic, Opus 5) was used to draft the Cup warm-up tests in this file.
# The author reviewed the code, ran the test suite, and verified the output.
# Reference: Anthropic. (2026). Claude (Opus 5) [Large language model].
#            https://claude.ai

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
