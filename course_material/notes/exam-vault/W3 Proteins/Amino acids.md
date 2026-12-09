---
aliases: [Amino acid, Amino acid classes, One-letter code, Three-letter code, HP model, HP sequence, Hydrophobic, Polar, Acidic amino acids, Basic amino acids, Aromatic, Aliphatic, Functional groups, Side chain]
tags: [week3, reference, calculation]
---
# Amino acids (classes, codes, HP model)

> **In one line:** 20 amino acids = **H₂N–CαH(R)–COOH**. The side chain **R** decides the class: **acidic (−), basic (+), aromatic (rings), aliphatic (carbon chains), polar (OH/amide/SH)**.

## Recognising an amino acid
- Backbone: **amino group (–NH₂ / –NH₃⁺)**, **α-carbon** with H, **carboxyl group (–COOH / –COO⁻)**, and the **side chain R**.
- In a structure drawing, look at R:
  - **–COOH / –COO⁻ in R** → **acidic** (D, E)
  - **extra –NH₂ / –NH₃⁺ / guanidinium / imidazole ring with N** → **basic** (K, R, H)
  - **benzene-type ring** → **aromatic** (F, W, Y)
  - **only C and H (CH₃, branched chains)** → **aliphatic** (A, V, L, I; M has S)
  - **–OH, –CONH₂, –SH** → **polar uncharged** (S, T, N, Q, C)

## The 20 amino acids
| 1 | 3 | Name | Class | HP | Charge at pH 7 | Free mass g/mol* |
|---|---|---|---|---|---|---|
| **G** | Gly | Glycine | smallest (R = H) | H/P (ambiguous) | 0 | 75.07 |
| **A** | Ala | Alanine | aliphatic | **H** | 0 | 89.09 |
| **V** | Val | Valine | aliphatic | **H** | 0 | 117.15 |
| **L** | Leu | Leucine | aliphatic | **H** | 0 | 131.17 |
| **I** | Ile | Isoleucine | aliphatic | **H** | 0 | 131.17 |
| **M** | Met | Methionine | aliphatic (S), start | **H** | 0 | 149.21 |
| **P** | Pro | Proline | cyclic, helix breaker | H (usually) | 0 | 115.13 |
| **F** | Phe | Phenylalanine | **aromatic** | **H** | 0 | 165.19 |
| **W** | Trp | Tryptophan | **aromatic** | **H** | 0 | 204.23 |
| **Y** | Tyr | Tyrosine | **aromatic** (+OH) | **H** (course) | 0 | 181.19 |
| **C** | Cys | Cysteine | polar, –SH (disulfides) | H (usually) | 0 | 121.16 |
| **S** | Ser | Serine | polar –OH | **P** | 0 | 105.09 |
| **T** | Thr | Threonine | polar –OH | **P** | 0 | 119.12 |
| **N** | Asn | Asparagine | polar amide | **P** | 0 | 132.12 |
| **Q** | Gln | Glutamine | polar amide | **P** | 0 | 146.15 |
| **D** | Asp | Aspartate | **acidic** | **P** | **−1** | 133.10 |
| **E** | Glu | Glutamate | **acidic** | **P** | **−1** | 147.13 |
| **K** | Lys | Lysine | **basic** | **P** | **+1** | 146.19 |
| **R** | Arg | Arginine | **basic** | **P** | **+1** | 174.20 |
| **H** | His | Histidine | **basic** (weak) | **P** | ~0 (+1 at acidic pH) | 155.16 |
*Standard free-amino-acid masses (the exam gives the masses you need; these are for checking).

Memory aids: acidic = **D, E** ("**D**ouble **E**vil −"), basic = **K, R, H**, aromatic = **F, W, Y**.

## HP model (Ken Dill, 1989)
- Reduce each residue to **H (hydrophobic)** or **P (polar)**.
- **Rule (course):** **aliphatic + aromatic → H**; **charged + H-bonding (OH, amide) → P**.
- **Example (Exercise 6a):** Y W E D K F R L → **H H P P P H P H**
- Even this toy model is hard: searching it is **NP-complete**; only ~2 % of 30-bead HP sequences have a unique ground state.
- In the exam you may get only the **chemical structure**: decide by the side chain (charged/OH/NH → P; pure C–H or ring → H).

## Related
[[Peptide mass and charge]] · [[Protein folding]] · [[Genetic code and codon table]] · [[Mutations and their effects]] (property changes, e.g. E6V)

*Source: BIO3 slides (HP model), Exercise 6a*
