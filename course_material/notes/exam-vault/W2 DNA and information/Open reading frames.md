---
aliases: [ORF, ORFs, Reading frame, Reading frames, Six reading frames, Chance ORF, ORF probability]
tags: [week2, formula, calculation]
---
# Open reading frames (ORFs)

> **In one line:** an ORF is **ATG … (same frame, no stop) … stop**. dsDNA has **6 reading frames** (3 per strand). Long ORFs almost never occur by chance, so **a long ORF ≈ a real gene**.

## Reading frames
- One strand can be read starting at position 1, 2 or 3 → **3 frames**.
- Two strands (the other strand read as the reverse complement) → **6 reading frames** in dsDNA.

## Formula: probability of an ORF of exactly L amino acids (one frame)
$$P = \frac{1}{64}\left(\frac{61}{64}\right)^{L-1}\frac{3}{64}$$
| Part | Meaning |
|---|---|
| 1/64 | first codon is ATG (start = Met, counts as aa #1) |
| (61/64)^(L−1) | the next L−1 codons are **not** stop |
| 3/64 | then a stop codon (**not** counted in L) |

## Formula: expected chance ORFs in a genome
$$N_{ORF} \approx 2 \times G \times P$$
- G = genome length in bp (an ORF can start at any position); **2** = both strands.

**Examples (Exercise 2):**
| L | P | Expected in 4 Mbp (2·4·10⁶·P) |
|---|---|---|
| 30 aa | (1/64)(61/64)²⁹(3/64) = **1.8·10⁻⁴** | **≈ 1500** |
| 100 aa | **6.3·10⁻⁶** | ≈ 50 |
| 300 aa | **4.3·10⁻¹⁰** | **≈ 0.003** → a 300-aa ORF is almost certainly a real gene |

> [!warning] Traps
> The stop is not counted in L. Use L−1 for the "not stop" factor (the start codon is already one codon). Count **amino acids**, not nucleotides (90 nt = 30 aa).

## Finding ORFs by hand (Exercise 2d)
1. Locate **every ATG** (in all frames).
2. From each ATG, step **3 bases at a time** until **TAA, TAG or TGA**.
3. Length = number of codons from ATG up to (not including) the stop.
- Exercise 2d answer: ORFs of 32 and 7 aa → **longest = 32 aa**.
- Python check: loop over every `i` where `seq[i:i+3] == "ATG"`, then step `j` by 3 until `seq[j:j+3]` is a stop, length = (j−i)/3. This is the solution in `week_2.ipynb` Q2d. Remember the reverse-complement strand too.

## Related
[[Genetic code and codon table]] · [[Information content and cell sizes]] · [[Central dogma]]

*Source: Exercise BIO2 Q2, quiz W2 (6 ORFs in dsDNA)*
