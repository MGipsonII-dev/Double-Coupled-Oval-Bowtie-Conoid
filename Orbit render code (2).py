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
