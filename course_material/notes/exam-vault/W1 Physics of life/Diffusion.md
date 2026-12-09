---
aliases: [Fick's law, Diffusion time, Diffusion distance, Stokes-Einstein, Stokes–Einstein, Random walk, Mean square displacement, Turing patterns, Pattern formation, Reaction-diffusion, Swim or wait, Drag force]
tags: [week1, formula, calculation]
---
# Diffusion

> **In one line:** diffusion is **fast over short distances and hopeless over long ones**, because **time ∝ distance²**.

## 1. Fick's law (flux)
$$j = -D\,\frac{\partial c}{\partial x}$$
| Symbol | Meaning | Unit |
|---|---|---|
| j | flux (amount per area per time) | mol m⁻² s⁻¹ |
| D | diffusion coefficient | m²/s |
| ∂c/∂x | concentration gradient | mol/m⁴ |
- The minus sign: molecules flow **down** the gradient (high → low).

## 2. Diffusion distance and time ⭐
$$\sqrt{\langle x^2\rangle} = \sqrt{2Dt} \quad\Rightarrow\quad t \approx \frac{x^2}{2D}$$
| Symbol | Meaning | Unit |
|---|---|---|
| ⟨x²⟩ | mean of x² over many particles | m² |
| x | distance travelled (rms) | m |
| t | time | s |
| D | diffusion coefficient (small molecule ≈ **10⁻⁹ m²/s**) | m²/s |
- **Why ⟨x²⟩ and not ⟨x⟩?** Steps in all directions are equally likely, so ⟨x⟩ = 0. ⟨x²⟩ grows with time and measures how far the particle has explored.
- 1D: 2Dt; (3D would be 6Dt, but the course uses 2Dt).

**Examples (D = 10⁻⁹ m²/s):**
| Distance | t = x²/2D | |
|---|---|---|
| 20 nm synaptic cleft | (2·10⁻⁸)²/(2·10⁻⁹) = **2·10⁻⁷ s** | fast ✔ |
| 10 µm cell | **0.05 s** | |
| 100 µm nerve cell | **5 s** | |
| 1 m brain → leg | 5·10⁸ s ≈ **16 years** ❌ | → the body uses **action potentials** (nerves) |
- 10× the distance → **100× the time**.

## 3. Stokes–Einstein (D from particle size)
$$D = \frac{k_B T}{6\pi\eta R}$$
| Symbol | Meaning | Value |
|---|---|---|
| k_BT | thermal energy | 4.1·10⁻²¹ J |
| η | viscosity (water) | 10⁻³ Pa·s |
| R | particle (hydrodynamic) radius | m |

**Example:** dopamine R ≈ 0.22 nm → D ≈ 10⁻⁹ m²/s. A protein **10× larger** → D ≈ **10⁻¹⁰ m²/s**, so it takes **10× longer** for the same distance (100 µm: 50 s).

## 4. Drag and power (bacterium swimming)
$$F = 6\pi\eta R v \qquad P = F\,v$$
- F = drag force (N), v = speed (m/s), P = power (W).

## 5. Swim or wait? (Exercise 2d)
Swimming wins when the swum distance beats diffusion: v·t = √(2Dt) ⇒
$$x^* = \frac{2D}{v}$$
**Example:** D = 500 µm²/s, v = 30 µm/s → x* = 2·500/30 ≈ **33 µm**. Beyond ~33 µm swimming pays off.
*Bonus:* P = 6πηRv² = 1.7·10⁻¹⁷ W for 1.1 s → 1.9·10⁻¹⁷ J. One glucose = 38 ATP × 20 k_BT = 3.1·10⁻¹⁸ J → only **~6 glucose molecules** needed.

## 6. Pattern formation (Turing patterns)
- Diffusion normally **evens out** gradients.
- But **reaction + diffusion** with an **activator** and an **inhibitor** that diffuse at **different rates** can make **stable patterns or oscillations** (Turing).
- Examples: animal coat patterns, guiding cell division (e.g. Min proteins in *E. coli*), colony patterns.

> [!tip] Exam answer: how can diffusion create patterns?
> When diffusion is coupled to chemical reactions between an activator and an inhibitor that diffuse at different speeds, the uniform state becomes unstable and stable spatial patterns or oscillations form (Turing patterns).

## Related
[[Physical constraints and transport]] · [[Laminar flow]] · [[Osmotic pressure and turgor]] · [[Biofilms]] (gradients in biofilms, t ~ L²/D) · [[Constants]]

*Source: BIO1 slides p.63–65, Exercise 2*
