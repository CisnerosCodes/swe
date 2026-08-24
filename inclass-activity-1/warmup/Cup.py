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
