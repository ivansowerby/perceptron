from typing import Callable, Sequence, Optional
from collections.abc import Iterable

def _is_array_like(obj) -> bool:
    return (isinstance(obj, Iterable) and \
            not isinstance(obj, (str, bytes)))

def map_deep(
        func: Callable,
        iterable: Sequence,
        stop: Optional[Callable] = None 
    ):
    if (stop == None and not _is_array_like(iterable)) or \
       (stop != None and stop(iterable)):
        return func(iterable)
    return [map_deep(func, item, stop) for item in iterable]
