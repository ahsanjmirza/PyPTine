# 🎉  **PyPTine** – A Tiny Yet Fun Path‑Tracer in Pure Python

> *“Can’t afford a GPU these days? Understandable. So just grab a laptop and let the CPU do its best.”*
> — *Your friendly neighborhood path‑tracer (not the creepy kind)*

---

## 📦 What Is This?

`PyPTine` is a **hand‑rolled, educational path‑tracer** written entirely in Python.
It’s:

- **Zero external dependencies** (except optional Open3D or Matplotlib for viewing).
- Built on the classic *Monte‑Carlo* algorithm used by production renderers like PBRT.
- Small enough to read in an afternoon, yet powerful enough to produce a photorealistic image of spheres, metals, glass, and diffuse walls.

> **Why Python?** Because it’s readable, fast enough for small scenes, and lets you play with the math without boilerplate.

---

## 🚀 Quick Start

1. **Create a virtual environment (recommended)**

   ```bash
   python -m venv .venv
   source .venv/bin/activate          # Windows: .\.venv\Scripts\activate
   ```
2. **Install the optional viewer**

   ```bash
   pip install numpy pillow matplotlib
   ```
3. **Run the renderer**

   ```bash
   python -m my_path_tracer.main          # package style – best practice
   ```

   *or, if you prefer the “quick‑and‑dirty” route:*

   ```bash
   python main.py                         # works too after the tiny sys.path tweak
   ```
4. **Result**
   After a few minutes you’ll find `images/render.png`.
   Open it, or let the script pop up an Matplotlib window.

---

## 📚 Inside the Project

| File                       | Purpose                                                                                  |
| -------------------------- | ---------------------------------------------------------------------------------------- |
| **`vec.py`**       | 3‑D vector math + helpers (`reflect`, `refract`, etc.) – the *math engine*.      |
| **`ray.py`**       | Simple ray class with `at(t)` for point lookup.                                        |
| **`hit.py`**       | Data structures to store hit information (`HitRecord`) and the `Hittable` interface. |
| **`shapes.py`**    | Geometry primitives (currently a sphere).                                                |
| **`materials.py`** | Three classic materials:`Lambertian`, `Metal`, `Dielectric`.                       |
| **`scene.py`**     | Holds all objects; finds the closest intersection.                                       |
| **`tracer.py`**    | Recursive path‑tracing logic (`trace`).                                               |
| **`renderer.py`**  | Orchestrates camera, sampling, image generation & optional display.                      |
| **`utils.py`**     | Small helpers –`clamp`, random helpers, etc. (see citation 2).                       |
| **`main.py`**      | Entry point that builds a random scene, renders it, and saves the PNG.                   |

> **Fun fact:** The code is heavily inspired by Ray Tracing in One Weekend (Peter Shirley).
> See the comments sprinkled throughout for little hints on how to extend or tweak things.

---

## 🎨 Customizing Your Scene

`main.py` builds a *random* scene each run, but you can easily replace it:

```python
world = HittableList()
world.add(Sphere(Vec3(0, 1, 0), 1.0, Dielectric(1.5)))   # glass sphere
```

Feel free to experiment with:

- **Materials**: tweak albedo values or add a new material class.
- **Camera**: change `look_from`, `vfov`, `aperture`.
- **Sampling**: increase `samples_per_pixel` for less noise (but more time).

---

## ⚙️ Extending the Renderer

| What you can add                          | Where to start                                                                     |
| ----------------------------------------- | ---------------------------------------------------------------------------------- |
| Additional shapes (plane, triangle, mesh) | `shapes.py` – implement new classes inheriting `Hittable`.                    |
| BVH acceleration structure                | In `scene.py`, replace the linear search with a tree.                            |
| Emissive materials / lights               | Add an `emit()` method in `Material`; modify `trace()` to add emitted light. |
| Importance sampling                       | Adjust the scatter function to bias towards brighter directions.                   |

---

## 📊 Performance Notes

- **CPU‑bound**: Uses pure Python loops; expect 1–2 k rays per second on a quad‑core laptop.
- **Memory‑light**: No huge data structures – only a few hundred spheres.
- **Parallelism** (future work): Use `multiprocessing` or `numba` to speed up pixel loops.

---

## 🛠️ Development & Testing

```bash
# Optional: install test dependencies
pip install pytest

# Run tests (you can add your own)
pytest
```

> **Tip:** Add a `tests/` folder with unit tests for vector ops, ray‑sphere intersection, etc. It’s quick and keeps the renderer bug‑free.

---

## 📜 License & Credits

- MIT License – feel free to copy, modify, or commercialise.
- Inspired by *Ray Tracing in One Weekend* (Peter Shirley) – classic path‑tracer example.
- Thanks to the open‑source community for Pillow, Open3D, and Matplotlib.

---

## 🎉 Happy Rendering!

Drop a star ⭐ if you enjoy this tiny project.Got ideas? Pull requests are welcome!
