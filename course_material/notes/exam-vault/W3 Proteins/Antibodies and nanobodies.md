---
aliases: [Antibody, Antibodies, Nanobody, Nanobodies, IgG, V(D)J recombination, Somatic hypermutation, Affinity maturation, Antivenom, LD50, LD₅₀, Venom, Western blot, Variable region, Epitope, Camelid antibodies]
tags: [week3, concept, formula, calculation]
---
# Antibodies, nanobodies & antivenom calculations

> **In one line:** antibodies are **large Y-shaped glycoproteins (IgG ≈ 150 kDa)** that bind targets with **high specificity and affinity**. **Nanobodies** are tiny single-domain antibodies from **camels/llamas**.

## Antibodies
- **Large glycoproteins** (proteins with sugars), 2 heavy + 2 light chains, **2 identical binding sites**.
- **Variable region** = antigen-binding site that recognises a specific **epitope**.
- **Role in biology:** mark pathogens for destruction, or block them directly (neutralise).
- **Diversity generation (no gene per antibody!):**
  1. **V(D)J recombination:** gene segments of the variable region are randomly combined → **> 10⁷ combinations**
  2. + errors in joining
  3. **Somatic hypermutation & affinity maturation:** after a first binder is selected, its B cells multiply with random point mutations, and better binders are selected (evolution inside you).
- **Applications:** **Western blot** (detect proteins), tissue **staining**/imaging, **diagnostics** (rapid tests), **therapeutics** (cancer; Alzheimer's: aducanumab, lecanemab), antivenom.

## Nanobodies
- **Heavy-chain-only antibodies** from **camelids** (found by chance in a student lab practical, VUB, Brussels); the nanobody is the single binding domain (~15 kDa).
- **Why better for some applications:**
  - **Small** → **penetrate tissue**, reach **clefts/active sites**, cleared quickly by the kidneys (imaging)
  - **Stable** against **proteases and low pH** → maybe **oral** drugs
  - **Easy and cheap to produce** in microbes (single domain)
- Uses: imaging (SPECT, super-resolution), targeting α-synuclein for degradation, recombinant **nanobody antivenom** (Nature 2025).

## Formula 1: how many people can one dose kill (LD₅₀)
$$N_{subjects} = \frac{m_{toxin}}{LD_{50}\times m_{body}}$$
| Symbol | Meaning | Unit |
|---|---|---|
| m_toxin | toxin dose | mg |
| LD₅₀ | dose that kills 50 % | mg per kg body mass |
| m_body | mass of one subject | kg |
**Example (Exercise 4a):** 290 mg / (0.389 mg/kg) = 745 kg of body mass → ÷ 80 kg = **≈ 9 people**; ÷ 0.025 kg = **≈ 30 000 mice**.

## Formula 2: antivenom vials (stoichiometry)
$$\bar M = \frac{\sum M_i\,p_i}{\sum p_i}\qquad n_{tox} = \frac{m_{inj}}{\bar M}\qquad m_{Ab} = n_{tox}\times r\times 150\,000\ \text{g/mol}$$
| Symbol | Meaning |
|---|---|
| M̄ | weighted average molar mass of the **relevant** toxins (divide by the relevant %, here 93.24, not 100) |
| m_inj | venom actually injected (here 50 % of the 290 mg maximum = 145 mg) |
| r | antibodies per toxin (4, conservative; theory 0.5 since IgG has 2 sites) |
| 150 000 g/mol | IgG molar mass |
**Example (Exercise 4b):**
1. M̄ = (50·38.46 + 30·19.48 + 14·4.3 + 9.5·17.8 + 28·13.2)/93.24 = **33.3 kDa**
2. n_tox = 0.145 g / 33 315 g/mol = **4.35·10⁻⁶ mol**
3. n_Ab = 4 × 4.35·10⁻⁶ = 1.74·10⁻⁵ mol → × 150 000 = **2.6 g**
4. 1 g/vial → round **up** → **3 vials**

## Related
[[Directed evolution and protein display]] (phage display) · [[IDPs, misfolding and phase separation]] · [[Protein production]] · [[Sequence space and mutant libraries]]

*Source: BIO3 slides "Antibodies", "Nanobodies", Exercise 4*
