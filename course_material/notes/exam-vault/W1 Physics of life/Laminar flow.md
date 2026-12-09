---
aliases: [Reynolds number, Poiseuille, Hagen-Poiseuille, Pressure-driven flow, Blood flow, Flow rate, Viscosity, Low Reynolds number]
tags: [week1, formula, calculation]
---
# Laminar, pressure-driven flow (Reynolds & Poiseuille)

> **In one line:** flow in biology has a **low Reynolds number**, so it is **laminar**. In a tube, the flow rate scales with **d⁴**.

## 1. Reynolds number
$$Re = \frac{\rho\,u\,L}{\eta} = \frac{\text{inertial forces}}{\text{viscous forces}}$$
| Symbol | Meaning | Unit |
|---|---|---|
| ρ | fluid density (water 1000) | kg/m³ |
| u | speed | m/s |
| L | size (length or diameter) | m |
| η | viscosity (water 10⁻³) | Pa·s |
- **Re ≪ 1 → laminar**, viscosity dominates, no coasting, mixing only by diffusion. Re ≫ 1 (~2000+) → turbulent.

**Example (quiz):** bacterium L = 1 µm, u = 30 µm/s → Re = 1000·3·10⁻⁵·10⁻⁶/10⁻³ = **3·10⁻⁵** → it stops instantly when it stops swimming.

## 2. Poiseuille flow rate
$$Q = \frac{\pi\,\Delta p\, d^4}{128\,\eta\, l}$$
## 3. Mean flow speed
$$\bar v = \frac{Q}{\pi d^2/4} = \frac{\Delta p\, d^2}{32\,\eta\, l}$$
| Symbol | Meaning | Unit |
|---|---|---|
| Q | volume flow rate | m³/s |
| v̄ | average speed | m/s |
| Δp | pressure drop | Pa |
| l | tube length | m |
| Δp/l | pressure gradient | Pa/m |
| d | tube **diameter** | m |
| η | viscosity | Pa·s |

**Example (Exercise 5):** d = 5 µm, Δp/l = 3000 Pa/cm = **3·10⁵ Pa/m**, η = 10⁻³
v̄ = 3·10⁵ · (5·10⁻⁶)² / (32·10⁻³) ≈ **2.3·10⁻⁴ m/s ≈ 0.2 mm/s**. Measured: 0.5 mm/s.
Why the difference? Blood is **not water** (red blood cells squeeze through in single file, non-Newtonian), and vessels are not rigid, smooth tubes.

> [!warning] Traps
> Pa/cm → Pa/m (×100). The formula uses the **diameter** d. Halving d cuts Q by **16×** (d⁴) and v̄ by 4× (d²), which is why narrowed arteries are dangerous.

## Why pressure-driven flow?
- Needed when transport must be **fast over long distances** (diffusion is too slow over > mm). The heart provides the pressure.

## Related
[[Diffusion]] · [[Capillarity]] · [[Physical constraints and transport]] · [[Constants]]

*Source: BIO1 slides p.65–66, Exercise 5*
