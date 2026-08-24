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
