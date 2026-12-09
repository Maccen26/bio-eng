---
aliases: [Genetic code, Codon table, Codon, Start codon, Stop codon, AUG, Translate RNA, Alternative genetic code, Doublet code, Number of encodings, Degenerate code, Redundant code, Codon bias]
tags: [week2, formula, calculation]
---
# The genetic code & codon table

> **In one line:** **64 triplet codons** → 20 amino acids + 3 stops. Triplets are the shortest that work (4² = 16 < 20 ≤ 4³ = 64), so the code is **redundant**.

## RNA codon table (DNA: replace U → T)
| 1st ↓ / 2nd → | **U**                                          | **C**                     | **A**                                  | **G**                                              |
| ------------- | ---------------------------------------------- | ------------------------- | -------------------------------------- | -------------------------------------------------- |
| **U**         | UUU UUC **Phe F**<br>UUA UUG **Leu L**         | UCU UCC UCA UCG **Ser S** | UAU UAC **Tyr Y**<br>UAA UAG **STOP**  | UGU UGC **Cys C**<br>UGA **STOP**<br>UGG **Trp W** |
| **C**         | CUU CUC CUA CUG **Leu L**                      | CCU CCC CCA CCG **Pro P** | CAU CAC **His H**<br>CAA CAG **Gln Q** | CGU CGC CGA CGG **Arg R**                          |
| **A**         | AUU AUC AUA **Ile I**<br>AUG **Met M (START)** | ACU ACC ACA ACG **Thr T** | AAU AAC **Asn N**<br>AAA AAG **Lys K** | AGU AGC **Ser S**<br>AGA AGG **Arg R**             |
| **G**         | GUU GUC GUA GUG **Val V**                      | GCU GCC GCA GCG **Ala A** | GAU GAC **Asp D**<br>GAA GAG **Glu E** | GGU GGC GGA GGG **Gly G**                          |

## Codons per amino acid (needed for counting)
| # codons | Amino acids                                                   |
| -------- | ------------------------------------------------------------- |
| **6**    | Leu L, Ser S, Arg R                                           |
| **4**    | Val V, Pro P, Thr T, Ala A, Gly G                             |
| **3**    | Ile I, **STOP**                                               |
| **2**    | Phe F, Tyr Y, His H, Gln Q, Asn N, Lys K, Asp D, Glu E, Cys C |
| **1**    | Met M, Trp W                                                  |
Check: 18 + 20 + 6 + 18 + 2 = 64 ✔. Amino-acid names/properties: [[Amino acids]]

## Shorten names and their codons

| Letter | 3-letter | Name | Codons |
|---|---|---|---|
| A | Ala | Alanine | 4 |
| R | Arg | Arginine | 6 |
| N | Asn | Asparagine | 2 |
| D | Asp | Aspartate | 2 |
| C | Cys | Cysteine | 2 |
| Q | Gln | Glutamine | 2 |
| E | Glu | Glutamate | 2 |
| G | Gly | Glycine | 4 |
| H | His | Histidine | 2 |
| I | Ile | Isoleucine | 3 |
| L | Leu | Leucine | 6 |
| K | Lys | Lysine | 2 |
| M | Met | Methionine | 1 |
| F | Phe | Phenylalanine | 2 |
| P | Pro | Proline | 4 |
| S | Ser | Serine | 6 |
| T | Thr | Threonine | 4 |
| W | Trp | Tryptophan | 1 |
| Y | Tyr | Tyrosine | 2 |
| V | Val | Valine | 4 |
## How to translate
1. Find **AUG** (start), read **in triplets** 5′→3′.
2. Look up each codon; stop at UAA/UAG/UGA (the stop is **not** an amino acid).
- **Example:** 5′-AUG GUC UAG-3′ → **Met-Val-Stop**.
- **Protein → DNA:** pick any codon per amino acid, swap U → T. MVRVAINGFG* → ATG GTA AGG GTA GCA ATA AAT GGT TTT GGT TAA.
- AUG also codes Met **inside** proteins. Codon usage differs between organisms (**codon bias**).

## Formula 1: number of DNA sequences encoding a peptide
$$N_{enc} = \prod_{i} (\text{codons for amino acid } i) \times 3_{\text{(stop)}}$$
**Example (Exercise 1b):** M V R V A I N G F G * → 1·4·6·4·4·3·2·4·2·4·**3** = **221 184**.
**Example 2:** M H K W * → 1·2·2·1·3 = **12**.
> [!warning] Don't forget the stop codon (×3). Arg/Leu/Ser have 6.

## Formula 2: alternative genetic codes
$$n^{L} \ge 20 \quad(\text{+1 if a stop codon is needed})$$
| Symbol | Meaning |
|---|---|
| n | number of different bases |
| L | codon length |
| nᴸ | number of possible codons |
**Examples:**
- 4 bases, doublets: 4² = **16** → can only encode 16 amino acids (too few).
- **2 bases:** 2⁴ = 16 < 20 ≤ 2⁵ = 32 → **L = 5**.
- **3 bases:** 3² = 9 < 20 ≤ 3³ = 27 → **L = 3**.
- **6 bases:** 6² = 36 ≥ 20 → **L = 2**.
- General: L = ⌈log(20)/log(n)⌉.

## Related
[[Central dogma]] · [[Open reading frames]] · [[Mutations and their effects]] (translate before and after a mutation) · [[Amino acids]]

*Source: BIO2 slides p.29–31, Exercise BIO2 Q1, Q3a*
