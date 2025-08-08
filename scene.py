# my_path_tracer/scene.py
from typing import List, Optional
from hit import HitRecord, Hittable

class HittableList(Hittable):
    """A collection of hittable objects. Finds the closest intersection."""
    __slots__ = ("objects",)

    def __init__(self):
        self.objects: List[Hittable] = []

    def add(self, obj: Hittable) -> None:
        self.objects.append(obj)

    def clear(self) -> None:
        self.objects.clear()

    def hit(self,
            ray,
            t_min: float = 0.001,
            t_max: float = float('inf')) -> Optional[HitRecord]:
        hit_anything = None
        closest_so_far = t_max

        for obj in self.objects:
            rec = obj.hit(ray, t_min, closest_so_far)
            if rec:
                closest_so_far = rec.t
                hit_anything = rec

        return hit_anything
