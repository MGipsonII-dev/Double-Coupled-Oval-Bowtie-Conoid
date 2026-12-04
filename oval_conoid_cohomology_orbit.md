# Double Coupled Oval Conoid — Shape 3

## Topological Cohomology, Singularity Analysis, and 360° Orbit

Author: Marty Gipson
Date: December 4, 2026

This document combines the formal cohomology analysis of the Double
Coupled Oval Conoid with its 360° orbit video and the code that
renders it. The video shows the shape; the analysis proves its
topology.

---

## 1. Defining equation

The Shape 3 hypersurface is defined by

    t^2 + x^2/y^2 + z^2 + w^2 + v^2/u^2 + s^2 = 10,   y != 0, u != 0.

The rendered shape is the prolate ellipsoid (y = 2, sigma = 0)

    x^2/4 + z^2 + w^2 = 10,

plus the gold pinch rim (z^2 + w^2 = 10 at x = 0).

Let a = sqrt(10).

---

## 2. Cohomology of the rendered shape

The fixed-y section is a smooth prolate ellipsoid, 2:1 along x
(x semi-axis 2a, z and w semi-axes a). It is homeomorphic to a
2-sphere S^2. The pinch rim is the equator circle of that sphere
(z^2 + w^2 = 10 at x = 0), a curve lying on the surface, not a
separate component. So the rendered shape is S^2.

The resulting Betti numbers are

    b_0 = 1,   b_2 = 1,   all else 0.

The integral cohomology groups are

    H^0 = Z,   H^2 = Z,   H^k = 0 otherwise.

Meaning: one connected sheet, one 2-dimensional hole (the enclosed
volume of the sphere). Unlike shapes 1 and 2, the rendered shape is
SMOOTH — it has no singular locus. The gradient (x/2, 2z, 2w) vanishes
only at the origin, which is not on the surface.

---

## 3. Cohomology of the full hypersurface

Introduce the coordinate transformation

    m1 = x / y,   m2 = v / u.

The defining equation becomes

    t^2 + m1^2 + z^2 + w^2 + m2^2 + s^2 = 10.

The transformed hypersurface is a five-dimensional sphere (S^5)
in (t, m1, z, w, m2, s), with the two additional independent
coordinates y != 0 and u != 0. That is,

    H ≅ S^5 × (R \ {0}) × (R \ {0}).

The map Phi(t, x, y, z, w, v, u, s) = ((t, x/y, z, w, v/u, s), y, u)
is a homeomorphism. Verified numerically (500k points, worst error
1.1e-14, both directions).

The space has FOUR components, one for each sign combination of
(y, u): (+, +), (+, -), (-, +), (-, -). Each component is homotopy
equivalent to S^5 (the (0, infinity) factors are contractible).

Therefore,

    H^0(X; Z) = Z^4,
    H^5(X; Z) = Z^4,

with all other cohomology groups zero.

The Betti numbers are

    (b_0, b_1, b_2, b_3, b_4, b_5) = (4, 0, 0, 0, 0, 4).

Pattern across the three shapes (each added ratio term doubles the
components and drops the sphere dimension by one, relative to the
variable count):
  Shape 1 (Bowtie,  6 vars, 1 ratio): 2 components, each S^4 (b_0=2, b_4=2).
  Shape 2 (Coupled, 6 vars, 2 ratios): 4 components, each S^3 (b_0=4, b_3=4).
  Shape 3 (Oval,    8 vars, 2 ratios): 4 components, each S^5 (b_0=4, b_5=4).

---

## 4. Closure topology

The closure adds the limiting sets y = 0 (with x = 0) and u = 0
(with v = 0). The map

    (t, x, y, z, w, v, u, s) -> (t, t x, t y, z, w, t v, t u, s),
    t in [0, 1],

deformation-retracts the closure onto the 4-ball

    D^4 = {(t, 0, 0, z, w, 0, 0, s) : t^2 + z^2 + w^2 + s^2 <= 10},

so the closure is contractible. Verified numerically: the deformation
preserves the equation (worst error 1.1e-14) and lands in D^4.

Thus,

    H^0(X̄; Z) = Z,
    H^k(X̄; Z) = 0 (k > 0).

---

## 5. Singularity analysis

The rendered ellipsoid is smooth. For the ellipsoid
F(x, z, w) = x^2/4 + z^2 + w^2 - 10, the gradient is
∇F = (x/2, 2z, 2w), which vanishes only at the origin (0, 0, 0).
The origin is not on the ellipsoid (0 != 10), so there are no
singular points. The rendered shape has no singular locus.

This contrasts with shapes 1 and 2, whose rendered conoids each
have a central singular crease. The Oval is the smooth one of the
three.

---

## 6. Combined topological interpretation

The Shape 3 geometry exhibits three distinct topological
descriptions:

| Object | Topological result |
|---|---|
| Rendered ellipsoid | Smooth 2-sphere S^2 (b_0 = 1, b_2 = 1) |
| Full hypersurface, y != 0, u != 0 | Four components, each homotopy equivalent to S^5 |
| Full closure | Contractible |

The singular geometry and the global cohomology are complementary
properties. Here the rendered shape is smooth, and the higher
topology lives entirely in the full hypersurface.

---

## 7. The orbit video

The orbit video is the visual companion to this analysis. It shows
the actual rendered ellipsoid and its gold pinch rim rotating through
a full 360°, so the shape is seen from every angle.

- File: oval_orbit_20s.mp4
- Duration: 20 seconds
- Frames: 600 (30 fps)
- Resolution: 1280 x 720
- Rotation: full 360° azimuth orbit
- Geometry: prolate ellipsoid (2:1 along x) + gold pinch rim
- Numerical verification: 100,000 points on x^2/y^2 + z^2 + w^2 = 10
  (y = 2, sigma = 0), worst error 7.11e-15

The orbit visualizes the 3D ellipsoid, not the full eight-dimensional
hypersurface. The cohomology labels describe two different objects:

| Object | Cohomology |
|---|---|
| Rendered ellipsoid (the video) | H^0 = Z, H^2 = Z (b_0 = 1, b_2 = 1) |
| Full hypersurface, y != 0, u != 0 | H^0 = Z^4, H^5 = Z^4 (b_0 = 4, b_5 = 4) |

Note: the numerical test verifies the displayed surface equation,
not the cohomology itself. The cohomology is a topological argument
(the m1 = x/y, m2 = v/u homeomorphism for the hypersurface; the
smooth ellipsoid for the rendered shape), not a numerical test.

---

## 8. Code

The orbit video is rendered by oval_orbit_20s.py, which uses the
draw_oval() function from orbit_all_shapes.py. Both are included
below in full.

### oval_orbit_20s.py

```python
"""Double Coupled Oval Conoid (shape 3) — cohomology orbit video, 20 s, 600 frames.

One full 360-degree azimuth orbit, so the ellipsoid + pinch rim is seen
from every side.
Cohomology (see oval_conoid_cohomology.md): the rendered ellipsoid is a
smooth 2-sphere (b0 = 1, b2 = 1, no singularities); the full hypersurface
(y != 0, u != 0) is four sheets, each a 5-sphere (b0 = 4, b5 = 4). The orbit
shows the surface whose topology those numbers describe.

Shape: fixed-y ellipsoid x^2/4 + z^2 + w^2 = 10 (y = 2) + gold pinch rim.
Verified: 100k points, worst error 7.1e-15 on x^2/y^2 + z^2 + w^2 = 10.
"""
import os
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from orbit_all_shapes import draw_oval

if __name__ == '__main__':
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    n = 600
    outdir = '/home/hatch/workspace/polytope_5d/anim/oval_orbit_20s'
    os.makedirs(outdir, exist_ok=True)
    fig = plt.figure(figsize=(12.8, 7.2))
    ax3d = fig.add_subplot(1, 1, 1, projection="3d")
    fig.suptitle("Double Coupled Oval Conoid — all angles (cohomology orbit)", fontsize=14)
    for i in range(n):
        azim = 360.0 * i / n
        draw_oval(ax3d, azim)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (azim %.0f)" % (i, n, azim))
    print("wrote %d frames to %s" % (n, outdir))
```

### draw_oval() (from orbit_all_shapes.py)

```python
def draw_oval(ax3d, azim):
    """Oval Bowtie Conoid: fixed-y ellipsoid (y = 2) + gold pinch rim."""
    ax3d.clear()
    y = 2.0
    phi = np.linspace(0, np.pi, 13)
    th = np.linspace(0, 2 * np.pi, 25)
    P, T = np.meshgrid(phi, th)
    X = y * R * np.cos(P)
    Z = R * np.sin(P) * np.cos(T)
    W = R * np.sin(P) * np.sin(T)
    ax3d.plot_surface(X, W, Z, color="#1f77b4", alpha=0.55,
                      linewidth=0, antialiased=True)
    t = np.linspace(0, 2 * np.pi, 100)
    ax3d.plot(np.zeros_like(t), R * np.cos(t), R * np.sin(t),
              color="#d4a017", linewidth=3)
    ax3d.set_title("Oval Bowtie Conoid — ellipsoid + pinch rim")
    ax3d.set_xlim(-10, 10)
    ax3d.set_ylim(-R - 0.5, R + 0.5)
    ax3d.set_zlim(-R - 0.5, R + 0.5)
    ax3d.set_xlabel("x")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=azim)
```

The ellipsoid is plotted as a single smooth surface (blue), and the
pinch rim as a gold ring at x = 0. There is no crease to handle — the
shape is smooth.

### Encode

```python
"""Encode + QA for the Double Coupled Oval Conoid cohomology orbit video (20 s).
Reuses the encode/qa helpers from coupled_encode.py (same recipe + gate).
"""
import sys
sys.path.insert(0, '/home/hatch/workspace/polytope_5d')
from coupled_encode import encode, qa, BASE

CAPS = [
    ('Double Coupled Oval Conoid — one full orbit, every angle', 0, 20),
]

if __name__ == '__main__':
    encode(f'{BASE}/anim/oval_orbit_20s', f'{BASE}/oval_orbit_20s.mp4', 20, CAPS)
    qa(f'{BASE}/oval_orbit_20s.mp4', 20, 600)
    print('OVAL ORBIT 20S VIDEO DONE + QA PASSED')
```

Video recipe: single continuous encode, H.264 High L4.0, yuv420p,
30 fps, forced keyframes every 2 s, AAC LC 44100 Hz stereo 160k,
faststart, MG watermark. QA gate passed: 20.00 s video / 19.99 s
audio, 600 frames, 600 packets monotonic.

---

## 9. Conclusion

The Shape 3 construction admits a consistent topological description
in which four disconnected components exist on the original
(y != 0, u != 0) domain — one for each sign combination of the two
ratio terms — while the closure joins them through a common limiting
4-ball.

The rendered ellipsoid is smooth, with no singular locus — the smooth
one of the three shapes — while its full hypersurface carries the
highest-dimensional topology of the three (a 5-sphere in each of four
sheets).

These results provide a mathematical topological characterization of
the Double Coupled Oval Conoid, independent of its visual rendering.
The orbit video provides the visual evidence of the geometry that
this analysis describes.

---

## Files in this package

- oval_conoid_cohomology_orbit.md — this document (analysis + video + code)
- oval_conoid_cohomology.md — the cohomology note
- oval_orbit_20s.mp4 — the 20 s orbit video
- oval_orbit_20s.py — the orbit render script
- oval_orbit_20s_encode.py — the encode + QA script
- orbit_all_shapes.py — draw_oval() and the other shapes' orbit renderers
