# my_path_tracer/ray.py
from vec import Vec3

class Ray:
    """A ray in 3‑D space: origin + t * direction."""
    __slots__ = ("origin", "direction")

    def __init__(self, origin: Vec3, direction: Vec3):
        self.origin = origin
        self.direction = direction

    def at(self, t: float) -> Vec3:
        """Return point along the ray at parameter t."""
        return self.origin + self.direction * t
