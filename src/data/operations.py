from typing import Callable
from data.utils.random import random_bool, random_bools

def _sample_binary(
        n: int,
        op: Callable[[bool, bool], bool]
    ) -> tuple[list[list[bool, bool]], bool]:
    X, y = [], []
    for i in range(n):
        X_i = random_bools(n = 2)
        try:
            y_i = op(*X_i)
        except:
            continue
        X.append(X_i)
        y.append(y_i)
    return (X, y)

def sample_and(n: int = 1):
    return _sample_binary(n,
        op = lambda a, b: a & b     
    )

def sample_xor(n: int = 1):
    return _sample_binary(n,
        op = lambda a, b: a ^ b     
    )

if __name__ == '__main__':
    from sys import argv
    args = argv[1:]
    n = 1 if len(args) == 0 else int(args[0])
    X, y = sample_and(n)
    print(
        X, y,
        sep = '\n'
    )
