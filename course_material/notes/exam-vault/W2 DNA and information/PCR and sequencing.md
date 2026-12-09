---
aliases: [PCR, Polymerase chain reaction, DNA amplification, Exponential amplification, Sequencing, Sequencing by synthesis, Nanopore sequencing, Sanger, Chain termination, Illumina, Taq polymerase, Primer]
tags: [week2, formula, calculation]
---
# PCR & DNA sequencing

> **In one line:** PCR **doubles a chosen DNA sequence every cycle** (heat → primers → extend). Sequencing reads bases by **fluorescent colour (synthesis)** or **ionic current (nanopore)**.

## PCR: principle (3 steps per cycle)
1. **Denature** (~95 °C): separate the two strands.
2. **Anneal** (~55 °C): **primers** (short DNA matching the target ends) bind.
3. **Extend** (~72 °C): **heat-stable polymerase (Taq)** builds the new strands.
- **Uses:** **detect** whether a sequence is present (COVID test: primers match viral RNA/cDNA, so amplification only happens if the virus is there) and **amplify trace DNA** (forensics, cloning, sequencing).

## PCR formula
$$N = N_0 \cdot 2^{n}$$
| Symbol | Meaning |
|---|---|
| N | number of copies after n cycles |
| N₀ | starting copies |
| n | number of cycles |
(Perfect efficiency. With efficiency E per cycle: N = N₀(1+E)ⁿ.)

**Examples:**
- 10 copies, 25 cycles → 10·2²⁵ = **3.4·10⁸ copies**
- 30 cycles → 2³⁰ ≈ **10⁹-fold**
- *Reverse:* how many cycles to go from 1 to 10¹²? n = log₂(10¹²) = 12/0.301 ≈ **40 cycles**

## Sequencing (3 generations)
| Generation | Method | Idea |
|---|---|---|
| 1st | **Chain termination (Sanger)** | strands of different lengths (stopped by terminator nucleotides) are separated by size |
| 2nd | **Sequencing by synthesis** (Illumina) | build the complementary strand; each added nucleotide gives a **fluorescent colour** that is read off |
| 3rd | **Nanopore** | pull one long DNA strand through a tiny pore; the **change in ionic current** identifies each base → **long reads**, portable |

- Personal genetic data is valuable to companies, so be careful who you give it to.

## Related
[[DNA structure and compaction]] · [[Central dogma]] · [[Genetic engineering and CRISPR]] · [[Exponential growth]] (same maths: 2ⁿ)

*Source: BIO2 slides p.16–20*
