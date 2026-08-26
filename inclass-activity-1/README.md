# In-Class Activity 1: Unit Testing

Grading program plus its unit tests, written with Python and `pytest`.

## Files

| File | Purpose |
| --- | --- |
| `GradeCalculator.py` | `GradeCalculator.get_grade(score)` -> letter grade |
| `GradeCalculatorTest.py` | 18 pytest cases covering the required scores |
| `warmup/Cup.py`, `warmup/CupTest.py` | CupTest warm-up exercise from the reference video |

## Grading scale

| Score | Grade |
| --- | --- |
| 90-100 | A |
| 80-89 | B |
| 70-79 | C |
| 60-69 | D |
| 0-59 | F |

Scores outside 0-100 raise a `ValueError`.

## Test cases

- **Normal:** 95, 85, 75, 65, 55
- **Boundary:** 100, 90, 89, 80, 79, 70, 69, 60, 59, 0
- **Invalid:** -1, 101 (expect `ValueError`)

## Setup

```
python -m pip install pytest pytest-mock
```

## Running

Run the tests:

```
python -m pytest GradeCalculatorTest.py -v
```

Run the program itself (prints every case):

```
python GradeCalculator.py
```

Run the warm-up:

```
cd warmup
python -m pytest CupTest.py -v
```

## Result

18 passed.

## AI Use Disclosure

Per the CSCI 4316 course syllabus (Lee, 2026, "AI Policy"), which requires that
students cite any AI-generated material that informed their work:

Claude (Anthropic, Opus 5) was used to draft the initial implementation of
`GradeCalculator.py`, `GradeCalculatorTest.py`, `warmup/Cup.py`, and
`warmup/CupTest.py`, and to draft this README. The author reviewed the code,
ran the test suite, and verified the results (18 passed / 5 passed).

Each source file carries the same disclosure in its header comment.

## References

Anthropic. (2026). *Claude* (Opus 5) [Large language model]. https://claude.ai

Lee, Y. (2026). *CSCI 4316 Software Engineering I course syllabus, Fall 2026*.
Texas A&M University-San Antonio. See `../docs/CSCI_4316_Syllabus_FA26.pdf`.

pytest Development Team. (2026). *pytest* (Version 9.1.1) [Software].
https://docs.pytest.org/
