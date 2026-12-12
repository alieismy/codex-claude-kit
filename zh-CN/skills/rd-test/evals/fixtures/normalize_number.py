"""Synthetic integer-range contract for the unit-test exercise."""


def normalize(n):
    if type(n) is int and 1 <= n <= 5:
        return n
    raise ValueError("expected an integer from 1 to 5")
