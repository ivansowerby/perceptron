from typing import Union, Iterable
from functools import reduce

def mean(
        iterable: Iterable
    ) -> float:
    return sum(iterable) / len(iterable)

def mul(
        iterable: Iterable
    ) -> int|float:
    return reduce(lambda a, b: a * b, iterable, 1)
