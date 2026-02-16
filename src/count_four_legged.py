from typing import Iterable, Optional

ANIMAL_LEGS = {
    "lion": 4, "deer": 4, "elephant": 4, "horse": 4, "dog": 4, "cat": 4,
    "monkey": 2, "parrot": 2, "ostrich": 2,
    "snake": 0, "worm": 0,
    "spider": 8, "ant": 6, "centipede": 100,
}

def count_four_legged_animals(animals: Optional[Iterable[str]]) -> int:
    if animals is None:
        return 0

    count = 0
    try:
        for a in animals:
            if not isinstance(a, str):
                continue
            if ANIMAL_LEGS.get(a.lower()) == 4:
                count += 1
    except TypeError:
        return 0

    return count
