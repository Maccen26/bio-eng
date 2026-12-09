---
aliases: [Enzymes, Enzyme, Catalysis, Activation energy, Energy landscape, Energy diagram, Rate-limiting step, Arrhenius, Rate constant, Nitrogenase, Haber-Bosch, Haber–Bosch, Nitrogen fixation, Carbonic anhydrase, Catalyst amount]
tags: [week3, formula, calculation]
---
# Enzymes & energy landscapes

> **In one line:** an enzyme **lowers the activation barrier ΔG‡** but **does not change ΔG** of the reaction. Rate ∝ **e^(−ΔG‡/RT)**, so **each 2.5 kJ/mol of barrier is a factor e ≈ 2.7**.

## What enzymes are & why they beat non-biological catalysts
- Protein catalysts for almost all cell reactions; active sites often contain **metal ions**.
- ✅ **Specificity & selectivity** (one substrate, one product, even one enantiomer)
- ✅ **Regulation** (allostery, kinetic control) → [[Allostery]]
- ✅ **Mild conditions** (room temperature, water, ambient pressure)
- ✅ Huge speed-ups (carbonic anhydrase: up to **600 000 reactions/s**)
- ❌ **Expensive to make** and **fragile** (denature).
- Enzymes catalyse **both directions** (they don't move the equilibrium).
- **Applications:** washing powder (lipases, proteases), cellulose/plastic degradation, CO₂ capture (carbonic anhydrase), green H₂, biofuels, high-value chemicals.

## Formula 1: rate vs barrier
$$k \propto e^{-\Delta G^{\ddagger}/RT} \qquad \frac{k_1}{k_2} = e^{-(\Delta G^{\ddagger}_1-\Delta G^{\ddagger}_2)/RT}$$
| Symbol | Meaning | Value |
|---|---|---|
| k | rate constant | s⁻¹ |
| ΔG‡ | activation barrier (valley → next peak) | kJ/mol |
| RT | thermal energy per mol | ≈ 2.5 kJ/mol (room T) |

**Example (Exercise 1c):** forward ΔG‡₂ = 10 kJ/mol, reverse 25 kJ/mol →
k₂/k₋₂ = e^((25−10)/2.5) = e⁶ ≈ **400**. Forward is ~400× faster.
**Example 2:** lowering a barrier by 10 kJ/mol → e^(10/2.5) = e⁴ ≈ **55× faster**.

## Reading an energy diagram (Exercise 1a/1b)
- **Rate-limiting step** = the **largest climb from a valley up to the next peak** (not the highest peak in absolute terms!).
- Forward vs backward rate of a step: compare the climb from the left valley vs from the right valley. A **smaller climb → larger k**.
- ΔG (overall) = product level − substrate level; unchanged by the enzyme.

## Formula 2: nitrogenase vs Haber–Bosch (Exercise 3)
- **Haber–Bosch:** N₂ + 3H₂ → 2NH₃, Fe catalyst, high T and p, ~**1 % of world energy**, CO₂ from natural gas (H₂ source).
  30 GJ/ton ÷ (10⁶ g / 17 g/mol = 58 800 mol/ton) = **510 kJ/mol NH₃**
- **Nitrogenase:** N₂ + 8H⁺ + 16 ATP + 8e⁻ → 2NH₃ + H₂ + … → **8 ATP per NH₃**
  8 × 12 k_BT × 2.5 kJ/mol = **240 kJ/mol NH₃**
- → Nitrogenase is **~2× more energy-efficient**.
- **Why so much energy if the reaction is exergonic?** N₂'s triple bond gives a **huge activation barrier**. A high T is needed for speed, but the reaction is **exothermic**, so **high T shifts the equilibrium away from NH₃** (Le Chatelier). High pressure is used to push it back.
- Nitrogenase needs ATP even though ΔG < 0, because the reaction is so hard kinetically.

## Formula 3: amount of catalyst (Exercise 3c)
$$m_{cat} = \frac{\text{production rate (mol/h)}}{\text{activity (mol g}^{-1}\text{h}^{-1})}$$
**Example:** 1 ton NH₃/h = 58 800 mol/h; activity 30 000 µmol/(g·h) = 0.03 mol/(g·h) → m = **2·10⁶ g ≈ 2 tons** of catalyst (same order for both!).
- More activity per mass: smaller particles (more surface) for the industrial catalyst; for the enzyme, a smaller scaffold or more active sites per mass.
- Ecological downside of Haber–Bosch fertiliser: **nitrogen runoff → eutrophication, dead zones** (quiz W4).

## Related
[[Directed evolution and protein display]] · [[Allostery]] · [[ATP turnover]] · [[Kinetic proofreading]] · [[Human impact, gene drives and de-extinction]]

*Source: BIO3 slides "Enzymes", Exercises 1 and 3*
