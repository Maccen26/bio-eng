---
aliases: [Information content, Sequence space, Combinatorial diversity, Bits, Bytes, Data density, Genome size, Transcriptome, Proteome, Metabolome, Ribosomes needed, Copy number, Molecules to concentration, log2]
tags: [week2, formula, calculation]
---
# Sequence space, information content & cell sizes

> **In one line:** **2 bits per nucleotide**, **5 bits per amino acid**, **⌈log₂N⌉ bits for a copy number ≤ N**, and 8 bits = 1 byte. The DNA is **not** the only information in a cell.

## 1. Sequence space (combinatorial diversity)
$$N_{DNA} = 4^{n} \qquad N_{protein} = 20^{n}$$
- n = sequence length. For dsDNA, count **one** strand (the other is fixed by pairing): 1000 bp → **4¹⁰⁰⁰** (not 4²⁰⁰⁰).
**Example (Exercise 3c), ordered:** DNA n=3: **64** < protein n=2: **400** < DNA n=5: **1024** < protein n=4: **160 000**.
- Compare: 20ⁿ vs 4ᵐ → take log₁₀: n·1.30 vs m·0.60.

## 2. Information in bits
$$I = \text{length} \times \log_2(\text{alphabet}) \quad;\quad \text{copy-number bits} = \lceil \log_2 N_{max} \rceil$$
| Symbol | Meaning |
|---|---|
| log₂4 = **2 bits** | per nucleotide |
| ⌈log₂20⌉ = **5 bits** | per amino acid (2⁵ = 32 ≥ 20) |
| ⌈log₂N⌉ | bits to store a copy number up to N (e.g. 300 000 → 19 bits; 10⁸ → 27 bits; 100 species → 7 bits) |
| 8 bits | = 1 byte |
- Tip: log₂x = ln x / ln 2 = log₁₀x / 0.301.

## 3. *E. coli* worked numbers (Exercise 4)
| Level | Input numbers | Calculation | Result |
|---|---|---|---|
| **Genome** | 4.6·10⁶ bp | 4.6·10⁶ × 2 / 8 | **1.15 MB** |
| Data density | in 1 µm³ = 10⁻¹⁸ m³ | 1.15·10⁻³ GB / 10⁻¹⁸ m³ | **≈ 10¹⁵ GB/m³** |
| **Transcriptome** | 1800 mRNAs, 1000 nt, ≤ 3 copies | 1800 × (2000 + 2) / 8 | **≈ 0.45 MB** |
| **Proteome** | 2300 proteins, 300 aa, max copy 300 000 | 2300 × (1500 + 19) / 8 | **≈ 0.44 MB** |
| **Metabolome** | top 100 species, 100 → 10⁸ copies | 100 × (7 + 27) / 8 | **≈ 425 bytes** |
- **Human:** 6.3·10⁹ bp × 2 / 8 = **1.6 GB**. Density in a 50 µm cell: 2.4·10¹³ GB/m³; in a 10 µm nucleus: 3·10¹⁵ GB/m³ → **125× denser** (= (50/10)³).
- Conclusion: DNA ≈ 1.2 MB, but the RNA + proteins + metabolites add about as much again (plus structure, location, modifications…). **You can't rebuild a cell from the DNA alone.**
- An SSD is less dense than DNA, even though DNA is only ~0.5 % of the cell's weight.
> [!warning] Notebook note
> In `week_2.ipynb` Q4a the MB conversion prints 0.45 and the density prints 1.575; the cells reuse variables from other parts. The correct values are **1.15 MB** and **≈ 1.15·10¹⁵ GB/m³**.

## 4. Ribosomes needed
$$N_{ribo} = \frac{N_{proteins} \times L_{aa}}{t_{double} \times v_{ribo}}$$
| Symbol | Meaning | *E. coli* |
|---|---|---|
| N_proteins | protein molecules per cell | 3·10⁶ |
| L_aa | average length | 300 aa |
| t_double | doubling time | 24 min = 1440 s |
| v_ribo | ribosome speed | 15 aa/s |
**Example:** 9·10⁸ aa / (1440 s × 15 aa/s) ≈ **4·10⁴ ribosomes**. That is more than the 1800 mRNAs because **many ribosomes translate one mRNA at once (polysomes)** and each mRNA is used many times.

## 5. Molecules → concentration
$$c = \frac{N}{N_A \cdot V}$$
| Symbol | Meaning | Unit |
|---|---|---|
| N | number of molecules | – |
| N_A | 6.02·10²³ | mol⁻¹ |
| V | volume in **litres** (1 µm³ = **10⁻¹⁵ L**) | L |
**Example:** 10⁸ molecules in 1 µm³ → 10⁸/(6.02·10²³·10⁻¹⁵) ≈ **0.17 M**; 100 molecules → **0.17 µM**. Handy: **1 molecule per µm³ ≈ 1.7 nM**.

## Related
[[Open reading frames]] · [[Genetic code and codon table]] · [[Sequence space and mutant libraries]] (protein version) · [[Genetic engineering and CRISPR]] (DNA as data storage)

*Source: Exercise BIO2 Q3–Q4, slides p.13, 22*
