"""GradeCalculator - converts a numeric score (0-100) into a letter grade."""


class GradeCalculator:
    """Assigns letter grades: A 90-100, B 80-89, C 70-79, D 60-69, F 0-59."""

    MIN_SCORE = 0
    MAX_SCORE = 100

    def get_grade(self, score):
        """Return the letter grade for `score`.

        Raises ValueError if the score is not a number in [0, 100].
        """
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Score must be a number: " + repr(score))
        if score < self.MIN_SCORE or score > self.MAX_SCORE:
            raise ValueError("Score must be between 0 and 100: " + str(score))

        if score >= 90:
            return "A"
        if score >= 80:
            return "B"
        if score >= 70:
            return "C"
        if score >= 60:
            return "D"
        return "F"


if __name__ == "__main__":
    calc = GradeCalculator()
    for s in [95, 85, 75, 65, 55, 90, 89, 80, 79, 70, 69, 60, 59, 0, 100]:
        print(f"Score {s:>3} -> Grade {calc.get_grade(s)}")

    for bad in [-1, 101]:
        try:
            calc.get_grade(bad)
        except ValueError as e:
            print(f"Score {bad:>3} -> ValueError: {e}")
