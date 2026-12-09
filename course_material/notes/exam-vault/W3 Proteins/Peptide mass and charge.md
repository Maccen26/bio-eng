---
aliases: [Molecular weight, Peptide molecular weight, Peptide mass, Peptide charge, Mass to charge, m/z, Mass spectrometry calculation, Net charge]
tags: [week3, formula, calculation]
---
# Peptide molecular weight, charge & m/z

> **In one line:** **mass = Σ free amino acids − 18.015 per peptide bond**. At very acidic pH: **charge = +1 (N-terminus) + #K + #R + #H**.

## 1. Molecular weight
$$M = \sum m_{aa} - (n-1)\cdot 18.015$$
| Symbol | Meaning | Unit |
|---|---|---|
| m_aa | molar mass of each **free** amino acid | g/mol |
| n | number of amino acids | – |
| n − 1 | number of peptide bonds (each releases one H₂O) | – |
| 18.015 | molar mass of water | g/mol |

**Example (Exercise 6c):** F G K A E L
Σ = 165.192 + 75.067 + 146.19 + 89.094 + 147.130 + 131.175 = 753.848
minus 5 × 18.015 = 90.075 → **M = 663.77 g/mol**

## 2. Charge
**Very acidic pH (everything protonated):**
$$z = 1_{\text{(N-terminus)}} + \#K + \#R + \#H$$
- The C-terminus and D/E are –COOH → **neutral**.
- FGKAEL → N-term + K = **z = +2**.

**Neutral pH (~7), rough rule:** z ≈ #K + #R − #D − #E (termini +1 and −1 cancel; H ≈ 0).
**Very basic pH:** z = −1 (C-term) − #D − #E (− #Y, #C at very high pH).

## 3. Mass-to-charge ratio (mass spectrometry)
$$\frac{m}{z} = \frac{M + z\cdot 1.008}{z}$$
- 1.008 g/mol = mass of each added proton (H⁺).
- **Example:** (663.77 + 2·1.008)/2 = **332.9**.

> [!warning] Traps
> Use **n−1** waters, not n. Don't forget the **N-terminus** in the charge. Add the proton masses before dividing by z.

## Related
[[Amino acids]] · [[Protein production]] (proteomics = mass spectrometry) · [[Proteomics and databases]] · [[W3 Overview]]

*Source: Exercise BIO3 Q6c*
