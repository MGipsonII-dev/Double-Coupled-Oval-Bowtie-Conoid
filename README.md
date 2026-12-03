# Oval Bowtie Conoid
**Author:** Marty Gipson  
**Date:** December 3, 2026  

[![DOI](https://zenodo.org/badge/github/1482372763.svg)](https://doi.org/10.5281/zenodo.24789688)

**Series:** Part III — Eight-Variable Extension of the [Coupled Bowtie Conoid](https://doi.org/10.5281/zenodo.24786045)  

![The Oval Bowtie Conoid](Hero%20%E2%80%94%20Oval%20Bowtie%20Conoid.png)

## Definition
The **Oval Bowtie Conoid** (also known as the **Coupled Oval Bowtie Conoid**) is an eight-variable rational hypersurface defined by the equation:

$$t^2 + \frac{x^2}{y^2} + z^2 + w^2 + \frac{v^2}{u^2} + s^2 = R^2 \quad (y \neq 0, \; u \neq 0)$$

Collapsing onto a 4-sphere core via two coupled slope ratios, its cross-sections unify three shapes in a single form — a 3D ellipsoid (oval) shell, a circular pinch rim, and the Bowtie Conoid:

$$t^2 + p^2 + z^2 + w^2 + q^2 + s^2 = R^2$$

where $p = x / y$ and $q = v / u$ are the two rational ratios.

Setting $v = 0$, $u = 1$, $t = s = 0$ isolates the 4D slice:

$$x = \pm y\sqrt{R^2 - z^2 - w^2}$$

whose fixed-$y$ sections are ellipsoids $x^2 / y^2 + z^2 + w^2 = R^2$, and whose $w = 0$ section is the Bowtie Conoid $x = \pm y\sqrt{R^2 - z^2}$.

## Orthographic & Perspective Views
Looking at the shape from every angle shows how one equation holds three geometries at once — an oval from the side, a circular pinch disk down the $x$-axis, and the Bowtie Conoid in the $w = 0$ cut:

![The Oval Bowtie Conoid — every angle](Every%20angle%20%E2%80%94%20Oval%20Bowtie%20Conoid.png)

## Key Geometric Properties
* **The Oval (Ellipsoid Sections at Fixed $y$):** Fixing $y$ turns the slice into a true 3D ellipsoid $x^2 / (y^2 R^2) + z^2 / R^2 + w^2 / R^2 = 1$. At $y = 2$ and $R^2 = 10$ it stretches along the $x$-axis to $\pm 6.32$ while $z$ and $w$ stay at $\pm 3.16$ — a 2:1 oval.
* **The Circle (The Pinch Rim):** When $x = 0$, the surface pinches onto the gold circle $z^2 + w^2 = R^2$ rather than pinching to a single point. At $R^2 = 10$ the rim has radius $3.16$, diameter $6.32$, and circumference $19.87$. Looking straight down the $x$-axis reveals this circular pinch disk.
* **The Conoid (The $w = 0$ Slice):** Setting $w = 0$ eliminates one circular dimension and reduces the equation to $x = \pm y\sqrt{R^2 - z^2}$ — recovering the original Bowtie Conoid as an exact equatorial cross-section.
* **The 4-Sphere Core:** Substituting the two rational ratios $p = x / y$ and $q = v / u$ collapses the eight coordinates into the standard equation of a 4-sphere in $(t, p, z, w, q, s)$ space.
* **The Pinch ($\sigma$-Slicing):** Grouping the extra variables into $\sigma^2 = t^2 + s^2$ shrinks the effective radius to $a = \sqrt{R^2 - \sigma^2}$. As $\sigma$ goes from $0$ to $R$, the circular pinch rim $z^2 + w^2 = R^2 - \sigma^2$ closes smoothly until the entire slice collapses onto the $y$-axis line at $\sigma = R$.

![The Oval Bowtie Conoid — ruled](Ruled%20%E2%80%94%20Oval%20Bowtie%20Conoid.png)

## Dimensional Slicing & Scaling
* **Sections at Fixed $y$:** As $y$ grows from $0.5$ to $3$, the ellipsoid stretches along the $x$-axis from $\pm 1.58$ to $\pm 9.49$ and flattens into a flat disk as $y \to 0$.

![The whole shape — y slices](Whole%20shape%20%E2%80%94%20y%20slices.png)

* **Scaling to $a = 10$:** Increasing $R^2$ from $10$ to $100$ expands the pinch circle to radius $10$ while preserving the exact oval, circle, and conoid geometry.

![The Oval Bowtie Conoid — a = 10](a%20%3D%2010%20%E2%80%94%20Oval%20Bowtie%20Conoid.png)

### Each Shape Alone — and All Together
Each of the three shapes inside the one equation, with its dimensions, and all three at the same exact time:

![The Oval — alone](The%20Oval%20%E2%80%94%20alone.png)

![The Circle — alone](The%20Circle%20%E2%80%94%20alone.png)

![The Conoid — alone](The%20Conoid%20%E2%80%94%20alone.png)

![All three at the same time](All%20three%20at%20the%20same%20time.png)

The conoid and the oval meet exactly on the curve $x = \pm 2\sqrt{10 - z^2}$ at $w = 0$, $y = 2$ — the conoid's cross-section there is the oval's cross-section.

## Full 3D Animations

https://github.com/MGipsonII-dev/Double-Coupled-Oval-Bowtie-Conoid/raw/main/Oval%20Bowtie%20Conoid%20%E2%80%94%20full%20video%2C%2045%20s.mp4

https://github.com/MGipsonII-dev/Double-Coupled-Oval-Bowtie-Conoid/raw/main/Oval%20Bowtie%20Conoid%20%E2%80%94%20orbit%2C%2030%20s.mp4

https://github.com/MGipsonII-dev/Double-Coupled-Oval-Bowtie-Conoid/raw/main/Oval%20Bowtie%20Conoid%20%E2%80%94%20sigma%20slicing%2C%2018%20s.mp4

## Related Work
* **Part I — Single-Ratio 6D Hypersurface & Bowtie Conoid:** Gipson, M. (2026). *A Six-Variable Hypersurface with a Rational Term (Bowtie Conoid)*. Zenodo. (https://doi.org/10.5281/zenodo.24768784)
* **Part II — Dual-Ratio 6D Hypersurface & Coupled Bowtie Conoid:** Gipson, M. (2026). *Coupled Bowtie Conoid: A Six-Variable Hypersurface with Dual Rational Terms*. Zenodo. (https://doi.org/10.5281/zenodo.24786045)

## Citation
> Gipson, M. (2026). *Oval Bowtie Conoid: An Eight-Variable Rational Hypersurface Unifying Oval, Circle, and Conoid* (v1.0.0).
[![DOI](https://zenodo.org/badge/github/1482372763.svg)](https://doi.org/10.5281/zenodo.24789688)
