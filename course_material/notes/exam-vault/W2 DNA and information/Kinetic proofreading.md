---
aliases: [Proofreading, Error rate, Translation accuracy, Specificity, GTP, Hopfield]
tags: [week2, concept, formula]
---
# Kinetic proofreading

> **In one line:** an extra, **energy-consuming intermediate step (GTP hydrolysis)** gives the ribosome a **second chance to reject a wrong tRNA**. **Accuracy costs energy.**

## Why it exists
- Equilibrium binding alone: the energy difference between a correct and a wrong tRNA (a few H-bonds) only gives an error ratio of about **0.1 (10 %)**.
- Real translation reaches **~10⁻⁴**. Errors are driven by entropy (like defects in a crystal), so beating them costs free energy.

## Formulas
**Equilibrium (one discrimination step):**
$$\frac{P_{err}}{P_{corr}} = e^{-(\varepsilon_{err}-\varepsilon_{corr})/k_BT}$$
**With one high-energy intermediate (two chances to fall off):**
$$\frac{P_{err}}{P_{corr}} = e^{-2(\varepsilon_{err}-\varepsilon_{corr})/k_BT}$$
| Symbol | Meaning |
|---|---|
| P_err / P_corr | ratio of wrong to correct incorporation |
| ε_err − ε_corr = Δε | binding-energy difference between wrong and right tRNA (J) |
| k_BT | thermal energy, 4.1·10⁻²¹ J |
- Each extra intermediate **multiplies** by the equilibrium factor once more (squares, cubes it…).

**Example:** if one equilibrium step gives 0.1, then Δε = k_BT·ln10 ≈ 2.3 k_BT; with one proofreading step → 0.1² = **0.01**; with two → **10⁻³**. The ~10⁻⁴ of real translation needs ≥ 1 more effective step.
> [!note] Uncertainty
> The repo's formula sheet writes "0.1 → 10⁻⁴" for one step, but the slide's formula (exponent ×2) gives 0.1 → 0.01. Use the slide formula: one extra step **squares** the error ratio.

## Mechanism (translation)
1. The tRNA arrives bound to EF-Tu·**GTP** → first check (wrong ones leave).
2. **GTP hydrolysis** (irreversible, costs energy) creates the intermediate.
3. **Second check**: wrong tRNA gets another chance to leave before the peptide bond forms.

> [!tip] Exam answer
> Kinetic proofreading is a mechanism where an energy-consuming, irreversible step (GTP hydrolysis) inserts an extra intermediate, so a wrongly bound tRNA gets a second chance to dissociate. This lowers the error rate far below what equilibrium binding allows (~10 % → ~10⁻⁴), and the price of lower error is free energy.

## Related
[[Central dogma]] · [[Genetic code and codon table]] · [[DNA structure and compaction]] (replication fidelity)

*Source: BIO2 slides p.32–33*
