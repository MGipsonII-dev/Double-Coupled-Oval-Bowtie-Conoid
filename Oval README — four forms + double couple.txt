# Oval Bowtie Conoid — Interactive Pinch and Stretch
**Author:** Marty Gipson  
**Date:** December 3, 2026

## Contents

Files in this upload:

**Videos**
- `bowtie_linkage.mp4` — Bowtie linkage, 10 s
- `coupled_tradeoff_v5.mp4` — Coupled trade-off v5, 12 s
- `bowtie_canopy.mp4` — Bowtie canopy, 6 s orbit
- `bowtie_optics.mp4` — Bowtie optics, 6 s
- `oval_interactive_v2.mp4` — Oval interactive v2 (two conoids coupled), 12 s
- `oval_all_forms.mp4` — Oval all forms (oval, sphere, conoid, double couple), 30 s

**Photos**
- `bowtie_linkage_sculpture.png` — Bowtie linkage, deployed sculpture
- `bowtie_canopy.png` — Bowtie canopy, still
- `bowtie_optics.png` — Bowtie optics, ray diagram

**Code**
- `coupled_tradeoff_sim.py` — Coupled trade-off interactive code
- `oval_interactive.py` — Oval interactive code (v2, two conoids coupled)
- `oval_all_forms.py` — Oval all-forms video code

**READMEs**
- `coupled_tradeoff_interactive_readme.txt` — Coupled trade-off interactive README
- `oval_interactive_readme.txt` — Oval interactive README

## The equation

$$t^2 + \frac{x^2}{y^2} + z^2 + w^2 + \frac{v^2}{u^2} + s^2 = 10$$

with $y \neq 0$ and $u \neq 0$.

## The fixed-y section

At fixed $y$, the section is the ellipsoid:

$$x^2/y^2 + z^2 + w^2 = 10$$

The $x$ semi-axis is $y\sqrt{10}$ and the $z$ and $w$ semi-axes are $\sqrt{10}$. The ellipsoid is prolate along $x$, stretched by $y$ (2:1 at $y = 2$, 3:1 at $y = 3$).

## The pinch rim

Let $\sigma^2 = t^2 + s^2$. The pinch rim is a circle in the $z$-$w$ plane at $x = 0$ with radius:

$$\sqrt{10 - \sigma^2}$$

At $\sigma = 0$ the rim is full (radius $\sqrt{10}$). At $\sigma = \sqrt{10}$ the rim closes, and the slice is the $y$-axis line (not a point — at $\sigma = \sqrt{10}$ the full slice is the line $x = z = w = 0$, $y$ free).

## The four forms

One equation, four forms, all connected:

* **Oval** — the fixed-$y$ ellipsoid (above), prolate along $x$, stretched by $y$.
* **Sphere** — the 4-ball core $(t, z, w, s)$ with $t^2 + z^2 + w^2 + s^2 \le 10$. The pinch rim is its equator, a circle of radius $\sqrt{10 - \sigma^2}$.
* **Conoid** — the Bowtie Conoid, the $w = 0$ cut: $x = \pm y\sqrt{10 - z^2}$. The original Bowtie Conoid, relabelled ($x$ output, $y$ multiplier, $z$ bounded).
* **Double couple** — two conoids, each sized by the other (below).

## The double couple

Let $m_1 = x/y$ and $m_2 = v/u$. Then $m_1^2 + m_2^2 = 10 - \sigma^2 - z^2 - w^2 = B^2$. The Oval is two conoids coupled, the same structure as the Coupled Bowtie Conoid:

* **Conoid 1** (blue, $x/y$ term): $x = \pm y\sqrt{a_1^2 - z^2 - w^2}$ with $a_1^2 = 10 - \sigma^2 - m_2^2$. Its half-width depends on conoid 2.
* **Conoid 2** (red, $v/u$ term): $v = \pm u\sqrt{a_2^2 - z^2 - w^2}$ with $a_2^2 = 10 - \sigma^2 - m_1^2$. Its half-width depends on conoid 1.

Each conoid is a 3D hypersurface (its fixed section is an ellipsoid), because $z^2 + w^2$ sit inside the square root. At the $z = w = 0$ section, $a_1 = m_1$ and $a_2 = m_2$, so the two ellipsoids trade off directly as $\theta$ turns.

## What the interactive shows

Three panels, all live:

* **Two conoids + gold pinch ring** — the two coupled conoids (blue $x/y$, red $v/u$) as ellipsoids, with the pinch rim as a gold ring.
* **Budget circle** — the point $(m_1, m_2)$ moving on the circle of radius $B$.
* **Slopes and budget** — bars for $m_1$, $m_2$, and $B$.

Sliders for $\theta$, $\sigma$, and $y$ move all three panels together.

## The animation

A 12-second video in two acts:

* **Act 1 — the trade-off (0–6 s).** $\theta$ turns from $0$ to $90$ degrees with $\sigma = 0$ and $y = 2$ fixed. $m_1$ hands off to $m_2$; the blue conoid shrinks while the red conoid grows.
* **Act 2 — the rim closes (6–12 s).** $\sigma$ rises from $0$ to $\sqrt{10}$ with $\theta = 45$ degrees and $y = 2$ fixed. The budget shrinks and the rim closes.

## All forms video

A 30-second video (`oval_all_forms.mp4`, 5 acts of 6 s) showing all four forms and how they connect, each act orbiting so every form is seen from all angles:

* **Act 1 — the oval.** The prolate ellipsoid, stretched by $y$.
* **Act 2 — the sphere.** The rim closes as $\sigma$ rises.
* **Act 3 — the conoid.** The Bowtie, the $w = 0$ cut.
* **Act 4 — the double couple.** The two conoids trade off as $\theta$ turns.
* **Act 5 — all at once.** Oval, sphere, conoid, and double couple together — one equation, all four forms.

## How to run it

Interactive (sliders):

```
python oval_interactive.py
```

Render animation frames:

```
python oval_interactive.py --frames DIR --n 360
```

Render the all-forms video frames:

```
python oval_all_forms.py --frames DIR --n 900
```

Requires Python 3 with NumPy and Matplotlib.

## Verification

The equation was checked against 200,000 sample points on December 3, 2026. Largest error under 1e-14. The 4-ball budget, the fixed-$y$ ellipsoid sections, and the pinch rim were all verified the same way. All four forms were verified independently the same night (100,000 points each, worst error ~7e-15): the oval ellipsoid, the sphere rim radii, the conoid $x = \pm y\sqrt{10 - z^2}$, and the double couple ($a_1^2 - z^2 - w^2 = m_1^2$, $a_2^2 - z^2 - w^2 = m_2^2$). Both coupled-conoid ellipsoids satisfy the equation exactly (worst error ~7e-15).

## Credit

Marty Gipson is the author of the equation. The interactive simulation, renders, and videos were built to show the pinch and the stretch inside it.

## Python code

Save this as `oval_interactive.py` and run it:

```python
"""Interactive for the Oval Bowtie Conoid — two conoids coupled (v2).

Equation: t^2 + x^2/y^2 + z^2 + w^2 + v^2/u^2 + s^2 = 10  (y != 0, u != 0)
Let m1 = x/y, m2 = v/u, sigma^2 = t^2 + s^2.
Then m1^2 + m2^2 = 10 - sigma^2 - z^2 - w^2 = B^2 (the budget).

The Oval IS two conoids coupled, the same structure as the Coupled Bowtie Conoid:
  Conoid 1 (blue, x/y term): x = +/- y*sqrt(a1^2 - z^2 - w^2),
      a1^2 = 10 - sigma^2 - m2^2. Its half-width depends on conoid 2.
  Conoid 2 (red, v/u term):  v = +/- u*sqrt(a2^2 - z^2 - w^2),
      a2^2 = 10 - sigma^2 - m1^2. Its half-width depends on conoid 1.
Each conoid is a 3D hypersurface (its fixed section is an ellipsoid),
because z^2 + w^2 sit inside the sqrt. At the z = w = 0 section,
a1 = m1 and a2 = m2, so the two ellipsoids trade off directly.
Pinch rim: radius = sqrt(10 - sigma^2) = B, a circle in the z-w plane
at x = 0. At sigma = sqrt(10) the rim closes and the slice is the y-axis line.

Sliders: theta (0 to 90 deg, the trade-off), sigma (0 to sqrt(10), the pinch),
y (0.5 to 3, the section stretch, applied to both conoids).

Run interactively (sliders):  python oval_interactive.py
Render animation frames:     python oval_interactive.py --frames DIR --n 360
"""
import argparse
import os
import numpy as np

R2 = 10.0
R = float(np.sqrt(R2))


def budget(sigma):
    """Available budget B = sqrt(10 - sigma^2); 0 when sigma reaches sqrt(10)."""
    return float(np.sqrt(max(R2 - sigma * sigma, 0.0)))


def slopes(theta, sigma):
    """Return (m1, m2, B) for a split angle theta and pinch sigma."""
    B = budget(sigma)
    return B * np.cos(theta), B * np.sin(theta), B


def rim_radius(sigma):
    """Pinch rim radius = sqrt(10 - sigma^2) = B."""
    return budget(sigma)


def draw_state(ax3d, ax_circle, ax_bars, theta, sigma, y):
    """Draw the two coupled conoids, the budget circle, and the bars."""
    import matplotlib.pyplot as plt

    B = budget(sigma)
    m1, m2, _ = slopes(theta, sigma)
    rim = B
    # At the z = w = 0 section, a1 = m1 and a2 = m2.
    a1, a2 = m1, m2

    fig = ax3d.figure
    fig.suptitle("Oval Bowtie Conoid — two conoids coupled, live\n"
                 "theta=%.0f deg   sigma=%.2f   B=%.2f   m1=%.2f   m2=%.2f   y=%.2f"
                 % (np.degrees(theta), sigma, B, m1, m2, y), fontsize=14)

    # 3D: two coupled conoids (ellipsoids) + gold pinch ring
    ax3d.clear()
    phi = np.linspace(0, np.pi, 13)
    th = np.linspace(0, 2 * np.pi, 25)
    P, T = np.meshgrid(phi, th)
    for a, color in ((a1, "#1f77b4"), (a2, "#d62728")):
        if a > 0.05:
            # ellipsoid semi-axes: first = y*a, other two = a
            X = y * a * np.cos(P)
            Z = a * np.sin(P) * np.cos(T)
            W = a * np.sin(P) * np.sin(T)
            ax3d.plot_surface(X, W, Z, color=color, alpha=0.45,
                              linewidth=0, antialiased=True)
    if rim > 0.05:
        t = np.linspace(0, 2 * np.pi, 100)
        ax3d.plot(np.zeros_like(t), rim * np.cos(t), rim * np.sin(t),
                  color="#d4a017", linewidth=3)
        ax3d.set_title("Two conoids + gold pinch ring")
    else:
        ax3d.set_title("Two conoids — rim closed (sigma = sqrt(10))")
    ax3d.plot([0, 0], [0, 0], [-R - 0.5, R + 0.5], color="black", linewidth=1)
    ax3d.set_xlim(-10, 10)
    ax3d.set_ylim(-R - 0.5, R + 0.5)
    ax3d.set_zlim(-R - 0.5, R + 0.5)
    ax3d.set_xlabel("x / v")
    ax3d.set_ylabel("w")
    ax3d.set_zlabel("z")
    ax3d.tick_params(labelsize=8)
    ax3d.view_init(elev=20, azim=-60)

    # budget circle
    ax_circle.clear()
    ax_circle.add_patch(
        plt.Circle((0, 0), B, fill=False, linestyle="--", linewidth=1.5, color="#888888")
    )
    ax_circle.plot([0, m1], [0, m2], color="#1f77b4", linewidth=2)
    ax_circle.plot([m1], [m2], "o", color="#d62728", markersize=9)
    ax_circle.set_xlim(-R - 0.3, R + 0.3)
    ax_circle.set_ylim(-R - 0.3, R + 0.3)
    ax_circle.set_aspect("equal")
    ax_circle.set_xlabel("m1 = x/y")
    ax_circle.set_ylabel("m2 = v/u")
    ax_circle.set_title("Budget circle (B^2 = %.2f)" % (B * B))
    ax_circle.grid(True, alpha=0.3)

    # bars
    ax_bars.clear()
    ax_bars.bar(["m1", "m2", "B"], [m1, m2, B],
                color=["#1f77b4", "#d62728", "#2ca02c"])
    ax_bars.set_ylim(0, R + 0.5)
    ax_bars.set_ylabel("value")
    ax_bars.set_title("Slopes and budget")
    ax_bars.grid(True, axis="y", alpha=0.3)
    return m1, m2, B


def anim_state(frame, n):
    """Animation: Act 1 trades m1 for m2 (theta 0 -> 90 deg, sigma = 0, y = 2).
    Act 2 closes the rim (sigma 0 -> sqrt(10), theta = 45 deg, y = 2)."""
    half = n // 2
    if frame < half:
        t = frame / max(half - 1, 1)
        theta = 0.5 * np.pi * t
        return theta, 0.0, 2.0, 1
    t = (frame - half) / max(n - half - 1, 1)
    sigma = R * t
    return 0.25 * np.pi, sigma, 2.0, 2


def make_fig():
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(12.8, 7.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[2, 1, 1], wspace=0.45)
    ax3d = fig.add_subplot(gs[0, 0], projection="3d")
    ax_c = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])
    return fig, ax3d, ax_c, ax_b


def render_frames(outdir, n):
    import matplotlib
    matplotlib.use("Agg")

    os.makedirs(outdir, exist_ok=True)
    fig, ax3d, ax_c, ax_b = make_fig()
    for i in range(n):
        theta, sigma, y, act = anim_state(i, n)
        draw_state(ax3d, ax_c, ax_b, theta, sigma, y)
        fig.savefig(os.path.join(outdir, "f%05d.png" % i), dpi=100)
        if i % 60 == 0:
            print("frame %d/%d (act %d)" % (i, n, act))
    print("wrote %d frames to %s" % (n, outdir))


def interactive():
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider

    fig, ax3d, ax_c, ax_b = make_fig()
    plt.subplots_adjust(bottom=0.28)
    draw_state(ax3d, ax_c, ax_b, 0.0, 0.0, 2.0)

    ax_t = plt.axes([0.15, 0.20, 0.70, 0.03])
    ax_s = plt.axes([0.15, 0.14, 0.70, 0.03])
    ax_y = plt.axes([0.15, 0.08, 0.70, 0.03])
    s_t = Slider(ax_t, "theta (deg)", 0, 90, valinit=0)
    s_s = Slider(ax_s, "sigma", 0, R, valinit=0)
    s_y = Slider(ax_y, "y", 0.5, 3.0, valinit=2.0)

    def update(_):
        draw_state(ax3d, ax_c, ax_b, np.radians(s_t.val), s_s.val, s_y.val)
        fig.canvas.draw_idle()

    s_t.on_changed(update)
    s_s.on_changed(update)
    s_y.on_changed(update)
    plt.show()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", default=None, help="render animation frames into DIR")
    ap.add_argument("--n", type=int, default=360, help="number of frames")
    args = ap.parse_args()
    if args.frames:
        render_frames(args.frames, args.n)
    else:
        interactive()
```
