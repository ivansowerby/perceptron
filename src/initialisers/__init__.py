from data.utils.random import random

def random_weights(n: int) -> list[float]:
    return [random() for _ in range(n)]
