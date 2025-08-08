import math
import random
from typing import Tuple

import numpy as np
from PIL import Image

# Correct
from vec import Vec3
from utils import clamp
from ray import Ray
from tracer import trace
from scene import HittableList
from materials import Lambertian, Metal, Dielectric
from shapes import Sphere


# ------------------------------------------------------------------
# Camera helpers
# ------------------------------------------------------------------
class Camera:
    """Simple pinhole camera with depth of field."""
    __slots__ = ("origin", "horizontal", "vertical",
                 "lower_left_corner", "lens_radius", "u", "v")

    def __init__(self,
                 look_from: Vec3,
                 look_at: Vec3,
                 vup: Vec3,
                 vfov: float,          # vertical field of view in degrees
                 aspect_ratio: float,
                 aperture: float,
                 focus_dist: float):
        self.lens_radius = aperture / 2.0

        theta = math.radians(vfov)
        h = math.tan(theta / 2.0)
        viewport_height = 2.0 * h
        viewport_width = aspect_ratio * viewport_height

        w = (look_from - look_at).normalize()
        u = vup.cross(w).normalize()
        v = w.cross(u)

        self.origin = look_from
        self.horizontal = u * viewport_width * focus_dist
        self.vertical = v * viewport_height * focus_dist
        self.lower_left_corner = (
            self.origin
            - self.horizontal / 2.0
            - self.vertical / 2.0
            - w * focus_dist
        )
        self.u = u
        self.v = v

    def get_ray(self, s: float, t: float) -> Ray:
        """Return a ray through the viewport coordinates (s,t)."""
        rd = random_in_unit_disk() * self.lens_radius
        offset = self.u * rd.x + self.v * rd.y
        direction = (
            self.lower_left_corner
            + self.horizontal * s
            + self.vertical * t
            - self.origin
            - offset
        )
        return Ray(self.origin + offset, direction)


# ------------------------------------------------------------------
# Random point in unit disk (used for depth of field)
# ------------------------------------------------------------------
def random_in_unit_disk() -> Vec3:
    while True:
        p = Vec3(random.uniform(-1, 1), random.uniform(-1, 1), 0.0)
        if p.length_squared() < 1.0:
            return p


# ------------------------------------------------------------------
# Gamma correction (sqrt) + clamping
# ------------------------------------------------------------------
def gamma_correct(color: Vec3) -> Tuple[int, int, int]:
    """Convert a floating‑point color in [0,1] to an RGB integer."""
    r = int(255 * clamp(math.sqrt(color.x), 0.0, 1.0))
    g = int(255 * clamp(math.sqrt(color.y), 0.0, 1.0))
    b = int(255 * clamp(math.sqrt(color.z), 0.0, 1.0))
    return r, g, b


# ------------------------------------------------------------------
# Main rendering routine
# ------------------------------------------------------------------
def render_image(width: int,
                 height: int,
                 samples_per_pixel: int,
                 max_depth: int,
                 camera: Camera,
                 world: HittableList) -> Image:
    """Render the scene into a Pillow image."""
    img = Image.new("RGB", (width, height))
    pixels = img.load()

    for j in range(height):
        print(f"Scanline {height - j}/{height}", end="\r")
        for i in range(width):
            pixel_color = Vec3(0.0, 0.0, 0.0)
            for _ in range(samples_per_pixel):
                u = (i + random.random()) / (width - 1)
                v = (j + random.random()) / (height - 1)
                r = camera.get_ray(u, v)
                pixel_color += trace(r, world, max_depth)

            scale = 1.0 / samples_per_pixel
            pixel_color *= scale
            pixels[i, height - j - 1] = gamma_correct(pixel_color)

    print("\nRendering finished.")
    return img

def show_image(img: Image) -> None:
    import matplotlib.pyplot as plt
    plt.imshow(np.asarray(img))
    plt.axis('off')
    plt.title("Rendered Image")
    plt.show()
