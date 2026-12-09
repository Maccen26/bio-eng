---
aliases: [Polymer stretching, Entropic spring, Stretching force, Kuhn length, Persistence length, Worm-like chain, ssDNA vs dsDNA, Freely jointed chain]
tags: [week3, formula, calculation]
---
# Entropic elasticity (stretching biopolymers)

> **In one line:** a stretched chain has **fewer conformations**, so it pulls back with a **purely entropic force** that **increases with temperature**.

## Formula
$$f = \frac{3\,k_BT\,R}{N\,l^2}\qquad l = 2\,l_p \qquad N = \frac{L}{l}$$
| Symbol | Meaning | Unit |
|---|---|---|
| f | force needed to hold the ends at distance R (restoring force has a − sign) | N |
| k_BT | thermal energy (4.1·10⁻²¹ J) | J |
| R | end-to-end distance | m |
| l | **Kuhn length** = 2 × persistence length | m |
| l_p | **persistence length** (stiffness) | m |
| N | number of Kuhn segments = contour length / Kuhn length | – |
| L | **contour length** (fully stretched length) | m |
- Substitute N = L/l → N l² = L·l → **f = 3k_BT R / (L l)** → at the same R and L, **f ∝ 1/l_p**: **floppier chains need more force**.

## Example (Exercise 2a): ssDNA vs dsDNA
- Same contour length L = 10 µm and same R = 5 µm.
- dsDNA: l_p = 50 nm → f = 60 fN (given).
- ssDNA: l_p = 2.2 nm.
- Ratio = l_ds / l_ss = 50 / 2.2 ≈ **23× larger force** for ssDNA (≈ 1.4 pN).

## Temperature (Exercise 2b)
- f ∝ T → **higher temperature → larger force** needed (an entropic spring gets **stiffer** when heated, unlike a metal spring). Like rubber.

> [!tip] Exam answer: why does stretching a polymer need force?
> Stretching reduces the number of conformations the chain can adopt, which lowers its entropy. The restoring force is therefore entropic (no bonds are strained), f = 3k_BT R/(N l²), and it grows linearly with temperature.

## Related
[[Protein folding]] (chain entropy) · [[DNA structure and compaction]] · [[W3 Overview]]

*Source: BIO3 slide "Entropic elasticity", Exercise 2*
