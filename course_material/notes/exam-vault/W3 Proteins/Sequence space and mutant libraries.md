---
aliases: [Sequence space, Peptide sequence space, Mutant library, Library size, Single mutants, Double mutants, Point mutants, Combinatorics]
tags: [week3, formula, calculation]
---
# Sequence space & mutant library sizes

> **In one line:** **20ⁿ** possible peptides of length n. Single mutants: **19n**. Double mutants: **n(n−1)/2 × 19²**.

## 1. Size of sequence space
$$N = 20^{n}\;(\text{protein}) \qquad N = 4^{n}\;(\text{DNA/RNA})$$
- n = length. A 100-aa protein: 20¹⁰⁰ ≈ 10¹³⁰ (more than atoms in the universe, ~10⁸⁰).
- **Examples:** 20² = 400; 20⁴ = **160 000**; 20¹⁰ ≈ 10¹³.
- Tip for big numbers: log₁₀(20ⁿ) = 1.30·n.

## 2. All single point mutants
$$N_1 = 19\,n$$
- At each of the n positions, **19 other** amino acids can replace the original.
- **Example (Exercise 5c):** n = 25 → 19 × 25 = **475**.

## 3. All double mutants
$$N_2 = \binom{n}{2}\cdot 19^2 = \frac{n(n-1)}{2}\cdot 361$$
- n(n−1)/2 = number of **unordered** position pairs (pair (3,7) = (7,3)).
- **Example:** n = 25 → 300 pairs × 361 = **108 300**.
- General k mutations: C(n,k)·19ᵏ.

## 4. Number of peptide species in a synthesis
- Each coupling either works or fails → up to **2ⁿ** species (→ [[Protein production]]).

> [!warning] Traps
> 19, not 20 (the original doesn't count as a mutation). Divide by 2 for pairs. Don't add singles to doubles unless asked.

## Related
[[Information content and cell sizes]] (DNA version, 4ⁿ) · [[Directed evolution and protein display]] · [[Antibodies and nanobodies]] · [[Protein production]]

*Source: Exercise BIO3 Q5c, BIO2 Q3*
