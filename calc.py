"""A tiny module to test."""


def average(numbers):
    """Return the average of a list of numbers. An empty list gives 0."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def pairs(numbers):
    """Split a list into groups of two."""
    return [tuple(numbers[i:i + 2]) for i in range(0, len(numbers), 2)]
