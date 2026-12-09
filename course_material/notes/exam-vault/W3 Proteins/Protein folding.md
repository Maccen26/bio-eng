---
aliases: [Folding, Folding problem, Protein folding problem, Levinthal paradox, Anfinsen, Folding funnel, Hydrophobic effect, Folding entropy, Marginal stability, Driving forces of folding]
tags: [week3, concept, formula, calculation]
---
# Protein folding (the folding problem & energetics)

> **In one line:** the **hydrophobic effect** drives folding, **chain entropy** opposes it, and **H-bonds roughly cancel**. These big terms nearly balance, so proteins are only **marginally stable**.

## The protein folding problem
- **Anfinsen's dogma** (Nobel 1972): the **native structure is determined by the amino-acid sequence alone**.
- **Levinthal paradox:** 100 aa × 3 states each = 3¹⁰⁰ ≈ 5·10⁴⁷ conformations; at 1 per ns, a random search takes **> 10³⁰ years**. Real proteins fold in ms–s → **folding can't be a random search**.
- **Solution:** a **funnel-shaped free-energy landscape** guides the chain downhill to the native state.
- "Folding problem" = (1) how the sequence encodes the structure (prediction → [[AlphaFold and structure prediction]]) and (2) how the protein finds it so fast.

## Forces in folding
| Contribution | Effect on folding | Notes |
|---|---|---|
| **Hydrophobic effect** | ✅ **main driving force** | mostly **entropic**: water around nonpolar groups is ordered; burying them frees water |
| **Hydrogen bonds** | ≈ neutral | 20–25 kJ/mol each, but about the **same number** in folded and unfolded states (with water) |
| **Chain (conformational) entropy** | ❌ **opposes** | the folded chain loses its freedom |
| Salt bridges, van der Waals, aromatic stacking, disulfides | ✅ small extra | |
→ Large terms nearly cancel → **ΔG_fold is small** (marginal stability), so proteins can unfold or misfold easily.

## Formula: folding entropy vs protein size ⭐ (lecture slide 9)
$$\Delta S = N\,k_B \ln \nu \quad\Rightarrow\quad T\Delta S = N\,RT\ln\nu \;\;(\text{per mol})$$
| Symbol | Meaning |
|---|---|
| ΔS | conformational entropy lost on folding |
| N | number of residues (amino acids) |
| ν | conformations per residue in the unfolded state (course: 3) |
| k_B / R | Boltzmann / gas constant (k_BT = 4.1·10⁻²¹ J; RT = 2.5 kJ/mol) |
- From S = k_B ln Ω with Ω = ν^N → S = N k_B ln ν. **Linear in N.**

**Example:** N = 100, ν = 3 → TΔS = 100 × 2.5 × ln 3 ≈ **275 kJ/mol ≈ 110 k_BT** (slide rounds to "~100 k_BT ~ 250 kJ/mol").
- Doubling the size (200 aa) → **double** the entropy cost (~550 kJ/mol). The hydrophobic gain must grow with it.

## Related
[[Amino acids]] (HP model) · [[Entropic elasticity]] · [[IDPs, misfolding and phase separation]] · [[Protein structure levels]] · [[Dissipative structures]]

*Source: BIO3 slides p.7–10 (red titles), quiz W3*
