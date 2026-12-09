---
aliases: [Bacterial growth, Growth rate, Specific growth rate, Generation time, Doubling time, Binary fission, Number of generations, Inoculum, Inoculation, Growth curve, mu]
tags: [week5, formula, calculation]
---
# Bacterial growth: generation time, growth rate, exponential growth ⭐

> **In one line:** bacteria grow by **binary fission** (1 → 2 → 4 …). In exponential phase **N = N₀·e^(µt)** with **µ = ln2/g = 0.693/g**.

## Symbols
| Symbol | Meaning | Unit |
|---|---|---|
| N | cells at time t | cells or cells/mL |
| N₀ | cells at time t₀ (inoculum) | cells/mL |
| µ | **specific growth rate** (increase of cells per biomass) | **h⁻¹** |
| g | **generation (doubling) time**: 1 cell → 2 | h |
| t − t₀ | elapsed time | h |
| n | number of generations (doublings) | – |

## Formula 1: exponential growth
$$N(t) = N_0\, e^{\mu (t - t_0)}$$
## Formula 2: specific growth rate from data
$$\mu = \frac{\ln N - \ln N_0}{t - t_0} = \frac{2.303\,(\log_{10} N - \log_{10} N_0)}{t - t_0}$$
## Formula 3: growth rate ↔ generation time
$$\mu = \frac{\ln 2}{g} = \frac{0.693}{g}$$
(Put N = 2N₀ and t − t₀ = g into formula 2.)
## Formula 4: number of generations
$$n = \log_2\frac{N}{N_0} = \frac{\ln(N/N_0)}{\ln 2} \approx 3.32\,\log_{10}\frac{N}{N_0} \qquad t = n\cdot g$$
## Formula 5: inoculum needed
$$N_0 = \frac{N}{e^{\mu t}}$$

## Worked examples (course quiz)
| Question | Calculation | Answer |
|---|---|---|
| g = 60 min → µ? | 0.693 / 1 h | **0.69 h⁻¹** |
| g = 20 min → µ? | 0.693 / (1/3 h) | **2.08 h⁻¹** |
| 1 → 10⁹ cells/mL: generations? | log₂(10⁹) = 9 × 3.32 | **≈ 30** (not 9!) |
| …how long with g = 20 min? | 30 × 20 min | **≈ 10 h** (9.97 h) |
| Reach 10⁹ in 9.9 h with g = 60 min: inoculum? | 10⁹ / e^(0.693·9.9) | **≈ 10⁶ cells/mL** |
| …with g = 30 min (µ = 1.386)? | 10⁹ / e^(1.386·9.9) | **≈ 10³ cells/mL** |
| …with g = 20 min? | 10⁹ / e^(2.08·9.9) | **≈ 1 cell/mL** |
| Data: 10⁴ → 10⁷ in 5 h: µ, g? | µ = ln(10³)/5 = 6.91/5 | **µ = 1.38 h⁻¹, g = 0.5 h** |

> [!warning] Traps
> - Generations use **log₂**, not log₁₀: "9" is the number of **10-fold** steps, not doublings. (`week_5.ipynb` Q4 says 9; the correct answer is **≈ 30**.)
> - Units: g in **hours** → µ in h⁻¹ (20 min = 0.333 h).
> - Don't drop µ in the exponent: N₀e^(µt), not N₀e^t.

## Doubling cheat sheet
2¹⁰ ≈ 10³ · 2²⁰ ≈ 10⁶ · 2³⁰ ≈ 10⁹ · 2⁴⁰ ≈ 10¹²

## Growth curve & what affects growth
- Phases: lag → **exponential (log)** → stationary → death.
- Growth depends on species, **temperature, pH, salinity, pressure**, physical structure, **nutrients**, host, microbial neighbours.
- g ranges from **10–20 min** (vibrios) to **20–50 h** (*Pelagibacter*, the most abundant ocean bacterium).
- **Inoculate** = add cells to fresh medium to start a culture (not vaccination!).

## Related
[[PCR and sequencing]] (same 2ⁿ maths) · [[Microbial evolution and heterogeneity]] · [[Adaptive laboratory evolution]] · [[Microorganisms and prokaryotes]]

*Source: BIO5 microbes slides "Microbial success: exponential growth", week_5.ipynb Q1–Q6*
