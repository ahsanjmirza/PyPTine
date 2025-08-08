# my_path_tracer/main.py
"""
Entry point for the simple path tracer.
Run either as a package:
    python -m my_path_tracer.main
or directly:
    python main.py   # requires absolute imports in all modules
"""

import os
import sys

# Make sure the current directory is on sys.path (needed only when run directly)
if __name__ == "__main__":
    sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from vec import Vec3
from shapes import Sphere
from materials import Lambertian, Metal, Dielectric
from scene import HittableList
from renderer import Camera, render_image, show_image

import random
import math
from pathlib import Path


def build_random_scene() -> HittableList:
    """Create a simple scene with many random spheres."""
    world = HittableList()

    # Ground sphere
    ground_material = Lambertian(Vec3(0.5, 0.5, 0.5))
    world.add(Sphere(Vec3(0.0, -1000.0, 0.0), 1000.0, ground_material))

    # Random spheres in the middle
    for a in range(-11, 12):
        for b in range(-11, 12):
            choose_mat = random.random()
            center = Vec3(a + 0.9 * random.random(),
                          0.2,
                          b + 0.9 * random.random())

            if (center - Vec3(4, 0.2, 0)).length() > 0.9:
                if choose_mat < 0.8:          # diffuse
                    albedo = Vec3(random.random(), random.random(), random.random())
                    mat = Lambertian(albedo)
                elif choose_mat < 0.95:       # metal
                    albedo = Vec3(0.5 * (1 + random.random()),
                                  0.5 * (1 + random.random()),
                                  0.5 * (1 + random.random()))
                    fuzz = 0.5 * random.random()
                    mat = Metal(albedo, fuzz)
                else:                         # glass
                    mat = Dielectric(1.5)

                world.add(Sphere(center, 0.2, mat))

    # Three big spheres
    world.add(Sphere(Vec3(0, 1, 0), 1.0, Dielectric(1.5)))          # glass
    world.add(Sphere(Vec3(-4, 1, 0), 1.0, Lambertian(Vec3(0.4, 0.2, 0.1))))   # diffuse
    world.add(Sphere(Vec3(4, 1, 0), 1.0, Metal(Vec3(0.7, 0.6, 0.5), 0.0)))     # shiny

    return world


def main() -> None:
    # Image settings
    aspect_ratio = 16.0 / 9.0
    image_width = 300
    image_height = int(image_width / aspect_ratio)
    samples_per_pixel = 10
    max_depth = 20

    # Camera
    cam_origin = Vec3(13, 2, 3)
    cam_target = Vec3(0, 0, 0)
    cam_up = Vec3(0, 1, 0)
    camera = Camera(
        look_from=cam_origin,
        look_at=cam_target,
        vup=cam_up,
        vfov=20.0,
        aspect_ratio=aspect_ratio,
        aperture=0.1,
        focus_dist=(cam_origin - cam_target).length()
    )

    # Scene
    world = build_random_scene()

    # Render
    image = render_image(
        width=image_width,
        height=image_height,
        samples_per_pixel=samples_per_pixel,
        max_depth=max_depth,
        camera=camera,
        world=world
    )

    # Save to disk
    out_dir = Path("images")
    out_dir.mkdir(exist_ok=True)
    image_path = out_dir / "render.png"
    image.save(str(image_path))
    print(f"Image saved to {image_path}")

    # Optionally show the result
    show_image(image)


if __name__ == "__main__":
    main()
