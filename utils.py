# my_path_tracer/utils.py
import math
import random
from typing import Tuple

def clamp(x: float, min_val: float, max_val: float) -> float:
    """Clamp a value to the inclusive range [min_val, max_val]."""
    return max(min_val, min(x, max_val))

# Small helpers for random numbers (useful in tests or other modules)
def random_float() -> float:
    """Return a random float in [0.0, 1.0)."""
    return random.random()

def random_int(low: int, high: int) -> int:
    """Return a random integer N such that low <= N < high."""
    return random.randint(low, high)
