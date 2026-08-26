# CSCI 4316 Software Engineering I - Fall 2026 - Dr. Young Lee
# In-Class Activity 1: Unit Testing (CupTest warm-up)
# Author: Adrian Cisneros
#
# AI Use Disclosure (per the course syllabus AI Policy):
# Claude (Anthropic, Opus 5) was used to draft the Cup warm-up class in this file.
# The author reviewed the code, ran the test suite, and verified the output.
# Reference: Anthropic. (2026). Claude (Opus 5) [Large language model].
#            https://claude.ai

"""Cup - warm-up class for the CupTest exercise (JUnit video, Python version)."""


class Cup:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.amount = 0

    def fill(self, ounces):
        if ounces < 0:
            raise ValueError("Cannot fill a negative amount")
        if self.amount + ounces > self.capacity:
            raise ValueError("Cup overflow")
        self.amount += ounces
        return self.amount

    def drink(self, ounces):
        if ounces < 0 or ounces > self.amount:
            raise ValueError("Cannot drink that amount")
        self.amount -= ounces
        return self.amount

    def is_empty(self):
        return self.amount == 0
