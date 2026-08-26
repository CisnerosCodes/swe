# CSCI 4316 Software Engineering I - Fall 2026 - Dr. Young Lee
# In-Class Activity 1: Unit Testing
# Author: Adrian Cisneros
#
# AI Use Disclosure (per the course syllabus AI Policy):
# Claude (Anthropic, Opus 5) was used to draft the pytest test cases in this file.
# The author reviewed the code, ran the test suite, and verified the output.
# Reference: Anthropic. (2026). Claude (Opus 5) [Large language model].
#            https://claude.ai

"""GradeCalculatorTest - pytest unit tests for GradeCalculator."""

import pytest

from GradeCalculator import GradeCalculator


@pytest.fixture
def calc():
    return GradeCalculator()


# ---------- Normal cases ----------
@pytest.mark.parametrize("score, expected", [
    (95, "A"),
    (85, "B"),
    (75, "C"),
    (65, "D"),
    (55, "F"),
])
def test_normal_cases(calc, score, expected):
    assert calc.get_grade(score) == expected


# ---------- Boundary cases ----------
@pytest.mark.parametrize("score, expected", [
    (100, "A"),   # upper limit
    (90, "A"),    # lowest A
    (89, "B"),    # highest B
    (80, "B"),    # lowest B
    (79, "C"),    # highest C
    (70, "C"),    # lowest C
    (69, "D"),    # highest D
    (60, "D"),    # lowest D
    (59, "F"),    # highest F
    (0, "F"),     # lower limit
])
def test_boundary_cases(calc, score, expected):
    assert calc.get_grade(score) == expected


# ---------- Invalid cases ----------
@pytest.mark.parametrize("score", [-1, 101])
def test_invalid_cases_raise_value_error(calc, score):
    with pytest.raises(ValueError):
        calc.get_grade(score)


def test_invalid_message_mentions_range(calc):
    with pytest.raises(ValueError, match="between 0 and 100"):
        calc.get_grade(101)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
