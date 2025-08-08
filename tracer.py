# my_path_tracer/tracer.py
from typing import Optional
import random
from ray import Ray
from scene import HittableList
from hit import HitRecord
from vec import Vec3

def trace(ray: Ray, world: HittableList, depth: int) -> Vec3:
    """
    Recursively compute the color seen along a ray.
    - `depth` limits how many times the ray can bounce.
    """
    if depth <= 0:
        return Vec3(0.0, 0.0, 0.0)

    hit_record = world.hit(ray)
    if hit_record:
        scatter_result = hit_record.material.scatter(ray, hit_record)
        if scatter_result:
            attenuation, scattered_ray = scatter_result
            return attenuation * trace(scattered_ray, world, depth - 1)
        else:
            return Vec3(0.0, 0.0, 0.0)

    # Background (simple sky gradient)
    unit_dir = ray.direction.normalize()
    t = 0.5 * (unit_dir.y + 1.0)   # y in [-1,1] → t in [0,1]
    return Vec3(1.0, 1.0, 1.0) * (1.0 - t) + Vec3(0.5, 0.7, 1.0) * t
