# my_path_tracer/shapes.py
import math
from vec import Vec3
from ray import Ray
from hit import HitRecord, Hittable
from typing import Optional

class Sphere(Hittable):
    """A sphere defined by center, radius and material."""
    __slots__ = ("center", "radius", "material")

    def __init__(self, center: Vec3, radius: float, material):
        self.center = center
        self.radius = radius
        self.material = material

    def hit(self, ray: Ray, t_min: float, t_max: float) -> Optional[HitRecord]:
        oc = ray.origin - self.center
        a = ray.direction.length_squared()
        half_b = oc.dot(ray.direction)
        c = oc.length_squared() - self.radius * self.radius
        discriminant = half_b * half_b - a * c

        if discriminant < 0:
            return None
        sqrt_d = math.sqrt(discriminant)

        # Find nearest root in the valid range.
        root = (-half_b - sqrt_d) / a
        if root < t_min or root > t_max:
            root = (-half_b + sqrt_d) / a
            if root < t_min or root > t_max:
                return None

        point = ray.at(root)
        outward_normal = (point - self.center) * (1.0 / self.radius)
        hit_record = HitRecord(point, outward_normal, root, True, self.material)
        hit_record.set_face_normal(ray, outward_normal)
        return hit_record
