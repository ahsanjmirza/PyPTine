# my_path_tracer/hit.py
from typing import Optional
from vec import Vec3
from ray import Ray

class HitRecord:
    """Stores information about a ray‑object intersection."""
    __slots__ = ("point", "normal", "t", "front_face", "material")

    def __init__(self,
                 point: Vec3,
                 normal: Vec3,
                 t: float,
                 front_face: bool,
                 material):
        self.point = point
        self.normal = normal
        self.t = t
        self.front_face = front_face
        self.material = material

    def set_face_normal(self, ray: Ray, outward_normal: Vec3) -> None:
        """Determine if the hit is on the front face and adjust normal."""
        self.front_face = ray.direction.dot(outward_normal) < 0
        self.normal = outward_normal if self.front_face else -outward_normal

class Hittable:
    """Abstract base class for any object that can be hit by a ray."""
    def hit(self, ray: Ray, t_min: float, t_max: float) -> Optional[HitRecord]:
        raise NotImplementedError
