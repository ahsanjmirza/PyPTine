# my_path_tracer/vec.py
import math
import random
from typing import Tuple

class Vec3:
    """Simple 3‑D vector with basic arithmetic and geometric helpers."""
    __slots__ = ("x", "y", "z")

    def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    # ------------------------------------------------------------------
    # String representation
    # ------------------------------------------------------------------
    def __repr__(self) -> str:
        return f"Vec3({self.x:.4f}, {self.y:.4f}, {self.z:.4f})"

    # ------------------------------------------------------------------
    # Arithmetic operators
    # ------------------------------------------------------------------
    def __add__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Vec3") -> "Vec3":
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __neg__(self) -> "Vec3":
        return Vec3(-self.x, -self.y, -self.z)

    def __mul__(self, t: float) -> "Vec3":          # scalar * vector
        if isinstance(t, (int, float)):
            return Vec3(self.x * t, self.y * t, self.z * t)
        elif isinstance(t, Vec3):                 # component‑wise multiplication
            return Vec3(self.x * t.x, self.y * t.y, self.z * t.z)
        raise TypeError(f"Unsupported operand type for '*': 'Vec3' and '{type(t)}'")


    def __rmul__(self, t: float) -> "Vec3":          # vector * scalar
        return self.__mul__(t)

    def __truediv__(self, t: float) -> "Vec3":
        if isinstance(t, (int, float)):
            inv = 1.0 / t
            return Vec3(self.x * inv, self.y * inv, self.z * inv)
        raise TypeError(f"Unsupported operand type for '/': 'Vec3' and '{type(t)}'")

    # ------------------------------------------------------------------
    # Dot & cross product
    # ------------------------------------------------------------------
    def dot(self, other: "Vec3") -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Vec3") -> "Vec3":
        return Vec3(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )

    # ------------------------------------------------------------------
    # Length & normalization
    # ------------------------------------------------------------------
    def length_squared(self) -> float:
        return self.dot(self)

    def length(self) -> float:
        return math.sqrt(self.length_squared())

    def normalize(self) -> "Vec3":
        l = self.length()
        if l > 0.0:
            return self / l
        return Vec3(0.0, 0.0, 0.0)

# ------------------------------------------------------------------
# Helper functions for physics
# ------------------------------------------------------------------
def reflect(v: Vec3, n: Vec3) -> Vec3:
    """Reflect vector v around normal n."""
    return v - n * (2 * v.dot(n))

def refract(v: Vec3, n: Vec3, eta_ratio: float) -> Vec3:
    """
    Refract vector v with normal n and ratio of indices of refraction.
    Uses Snell's law.
    """
    cos_theta = min((-v).dot(n), 1.0)
    r_out_perp = (v + n * cos_theta) * eta_ratio
    r_out_parallel = n * (-math.sqrt(abs(1.0 - r_out_perp.length_squared())))
    return r_out_perp + r_out_parallel

def random_in_unit_sphere() -> Vec3:
    """Return a random point inside the unit sphere."""
    while True:
        p = Vec3(random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))
        if p.length_squared() < 1.0:
            return p

def random_unit_vector() -> Vec3:
    """Return a random unit vector."""
    return random_in_unit_sphere().normalize()

# ------------------------------------------------------------------
# Small helper for near‑zero checks (used in some material code)
# ------------------------------------------------------------------
def near_zero(v: Vec3) -> bool:
    s = 1e-8
    return abs(v.x) < s and abs(v.y) < s and abs(v.z) < s
