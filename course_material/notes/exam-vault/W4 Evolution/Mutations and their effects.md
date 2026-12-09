---
aliases: [Point mutation, Point mutations, Silent mutation, Missense, Nonsense, Frameshift, Indel, Insertion, Deletion, Transition, Transversion, Stop-loss, Effect of nucleotide changes, Purine, Pyrimidine, Synonymous mutation]
tags: [week4, calculation, method]
---
# Mutations & their effect on the protein ⭐ (W4 calculation)

> **In one line:** **translate both versions codon by codon** with the codon table and compare. Then judge the **property change** (charge, hydrophobicity, size).

## Method (exam recipe)
1. Find the reading frame (start at AUG/ATG, or use the given frame).
2. Split into **codons** (triplets) and translate **before** and **after** with [[Genetic code and codon table]] (DNA: T ↔ RNA: U).
3. Classify the change (table below).
4. **Missense?** Compare the amino-acid **properties** with [[Amino acids]] (charged ↔ hydrophobic is a big change).
5. **Indel?** If the length change **mod 3 ≠ 0** → frameshift: re-translate everything downstream.

## Types of point mutations (DNA level)
- **Transition:** purine ↔ purine (**A ↔ G**) or pyrimidine ↔ pyrimidine (**C ↔ T**). More common.
- **Transversion:** purine ↔ pyrimidine (A/G ↔ C/T).
- Purines = **A, G** (two rings); pyrimidines = **C, T, U** (one ring).

## Effects on the protein
| Type | What happens | Example (DNA codon) | Severity |
|---|---|---|---|
| **Silent (synonymous)** | same amino acid (code redundancy, often the 3rd base) | GAG (Glu) → GA**A** (Glu) | none |
| **Missense** | different amino acid | GAG (Glu) → G**T**G (**Val**) = **sickle cell E6V**: charged → hydrophobic | mild → severe (depends on property change) |
| **Nonsense** | codon → **premature stop** | AAG (Lys) → **T**AG (stop) | usually severe (truncated protein) |
| **Stop-loss** | stop → amino acid | TAA → **C**AA (Gln) | protein gets too long |
| **Frameshift** | insertion/deletion **not a multiple of 3** | delete 1 base | **everything downstream garbled**, usually an early stop |
| **In-frame indel** | ±3 bases (multiple of 3) | delete 3 bases | one amino acid lost/gained |

**Worked example:** 5′-ATG GAG AAG TGG-3′ → Met-Glu-Lys-Trp
- A→T at position 5: ATG G**T**G AAG TGG → Met-**Val**-Lys-Trp: **missense**, charged (−) → hydrophobic.
- Delete the G at position 4: ATG AGA AGT GG… → Met-**Arg-Ser**-…: **frameshift**.
- G→A at position 12: TG**G** → TG**A** = stop → Met-Glu-Lys-**STOP**: **nonsense** (Trp lost).

## Property-change checklist (missense)
- Charge change? (D/E −, K/R/H +) → can break salt bridges and binding.
- Hydrophobic ↔ polar? (surface hydrophobic patch → aggregation, e.g. E6V)
- Size (G, P are special; W is big), Cys (disulfides), Pro (breaks helices).
- Mutations in **regulatory regions** change **expression**, not the protein → [[Sources of genetic variation]].

## Related
[[Genetic code and codon table]] · [[Amino acids]] · [[IDPs, misfolding and phase separation]] (sickle cell) · [[Mutagens]] · [[Open reading frames]]

*Source: BIO4 slide "The effects of single point mutations", exam list BIO4*
