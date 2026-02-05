from utils import mean
from operator import eq

def accuracy(truths, preds) -> float:
    return mean(
        tuple(map(
            lambda compare: eq(*compare),
            zip(truths, preds)
        ))
    )
