from random import uniform
from os import urandom

def random(n: int = 4) -> float:
    """
    NEEDS FIXING
    """
    # return urandom(n)[0] / (2 ** (n * 8) - 1)
    return uniform(-1, 1)

def random_bool() -> bool:
    return bool(urandom(1)[0] & 1);

def random_bools(n: int) -> list[bool]:
    return [random_bool() for _ in range(n)]

if __name__ == '__main__':
    from sys import argv
    args = argv[1:]
    n = 1 if len(args) == 0 else int(args[0]) 
    count = [0, 0]
    for _ in range(n):
        b = random_bool()
        count[b] += 1
    zeros, ones = count
    print(
        f'Zero Count: {zeros}',
        f'One  Count: {ones}',
        sep = '\n'
    )
