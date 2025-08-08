# my_path_tracer/materials.py
import math
import random
from typing import Tuple, Optional

from vec import Vec3, random_in_unit_sphere, reflect, refract, near_zero
from ray import Ray
from hit import HitRecord

class Material:
    """Base class for surface materials."""
    def scatter(self, ray_in: Ray, hit_record: HitRecord) -> Optional[Tuple[Vec3, Ray]]:
        raise NotImplementedError

# ---------------------------------------------------------------
# Lambertian (diffuse)
# ---------------------------------------------------------------
class Lambertian(Material):
    __slots__ = ("albedo",)

    def __init__(self, albedo: Vec3):
        self.albedo = albedo

    def scatter(self, ray_in: Ray, hit_record: HitRecord) -> Optional[Tuple[Vec3, Ray]]:
        target = hit_record.point + hit_record.normal + random_in_unit_sphere()
        scattered = Ray(hit_record.point, target - hit_record.point)
        attenuation = self.albedo
        return attenuation, scattered

# ---------------------------------------------------------------
# Metal (specular with fuzz)
# ---------------------------------------------------------------
class Metal(Material):
    __slots__ = ("albedo", "fuzz")

    def __init__(self, albedo: Vec3, fuzz: float):
        self.albedo = albedo
        self.fuzz = min(fuzz, 1.0)

    def scatter(self, ray_in: Ray, hit_record: HitRecord) -> Optional[Tuple[Vec3, Ray]]:
        reflected = reflect(ray_in.direction.normalize(), hit_record.normal)
        scattered_dir = reflected + random_in_unit_sphere() * self.fuzz
        if scattered_dir.dot(hit_record.normal) > 0:
            scattered = Ray(hit_record.point, scattered_dir)
            attenuation = self.albedo
            return attenuation, scattered
        else:
            return None

# ---------------------------------------------------------------
# Dielectric (glass / transparent)
# ---------------------------------------------------------------
class Dielectric(Material):
    __slots__ = ("ir",)

    def __init__(self, refractive_index: float):
        self.ir = refractive_index  # Index of Refraction

    def scatter(self, ray_in: Ray, hit_record: HitRecord) -> Optional[Tuple[Vec3, Ray]]:
        attenuation = Vec3(1.0, 1.0, 1.0)
        refraction_ratio = (1.0 / self.ir) if hit_record.front_face else self.ir

        unit_dir = ray_in.direction.normalize()
        cos_theta = min((-unit_dir).dot(hit_record.normal), 1.0)
        sin_theta = math.sqrt(1.0 - cos_theta * cos_theta)

        cannot_refract = refraction_ratio * sin_theta > 1.0
        if cannot_refract or Dielectric.schlick(cos_theta, refraction_ratio) > random.random():
            direction = reflect(unit_dir, hit_record.normal)
        else:
            direction = refract(unit_dir, hit_record.normal, refraction_ratio)

        scattered = Ray(hit_record.point, direction)
        return attenuation, scattered

    @staticmethod
    def schlick(cosine: float, ref_idx: float) -> float:
        """Schlick's approximation for reflectance."""
        r0 = (1 - ref_idx) / (1 + ref_idx)
        r0 = r0 * r0
        return r0 + (1 - r0) * ((1 - cosine) ** 5)
