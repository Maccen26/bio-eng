---
aliases: [Needleman-Wunsch, Needleman–Wunsch, Sequence alignment, Alignment, Phylogenetic tree, Phylogeny, Scoring system, Gap penalty, Dynamic programming, Evolutionary distance, Molecular clock]
tags: [week4, concept, formula]
---
# Sequence alignment (Needleman–Wunsch) → phylogenetic trees

> **In one line:** align sequences with a **scoring system** (match +1, mismatch −1, gap −1). Scores → **distances** → **cluster into a tree**.

## Why a scoring system?
- Alignment is **not uniquely defined**. You must decide how much **mismatches** and **gaps (indels)** cost; then the "best" alignment is the highest-scoring one.

## Needleman–Wunsch (1970, global alignment, dynamic programming)
$$F(i,j) = \max\begin{cases}F(i-1,j-1) + s(a_i,b_j) & \text{(diagonal: match/mismatch)}\\ F(i-1,j) - 1 & \text{(gap in } b)\\ F(i,j-1) - 1 & \text{(gap in } a)\end{cases}$$
| Symbol | Meaning |
|---|---|
| F(i,j) | best score aligning the first i letters of a with the first j letters of b |
| s(aᵢ,bⱼ) | +1 if the letters match, −1 if they don't |
| −1 | gap penalty |
| First row/column | 0, −1, −2, −3, … (gaps only) |

**Example:** a = GCAT, b = GAT
|   | – | G | A | T |
|---|---|---|---|---|
| – | 0 | −1 | −2 | −3 |
| G | −1 | **1** | 0 | −1 |
| C | −2 | **0** | 0 | −1 |
| A | −3 | −1 | **1** | 0 |
| T | −4 | −2 | 0 | **2** |
- Final score (bottom right) = **2**. **Traceback** (follow the arrows back to the start): `GCAT` / `G-AT` → 3 matches (+3), 1 gap (−1) = 2 ✔

## From alignments to trees
1. Align all pairs of sequences (protein or rRNA).
2. Convert similarity scores → **evolutionary distances** (fewer matches = more distant).
3. **Cluster**: the most similar sequences join first → branching **phylogenetic tree**.
- **Molecular clocks:** proteins can date splits, but **different proteins change at different rates** (critical, mutation-sensitive proteins change slowly). Ancestral proteins can even be reconstructed.
- In Python you can do this with a small double loop, or Biopython `pairwise2`/`PairwiseAligner`.

> [!tip] Exam answer
> Sequences are aligned with a scoring system that rewards matches and penalises mismatches and gaps (e.g. Needleman–Wunsch). The alignment scores give pairwise evolutionary distances, and clustering by distance gives a phylogenetic tree whose branch points show common ancestors.

## Related
[[LUCA and the tree of life]] · [[Microbial diversity and rRNA]] · [[Mutations and their effects]] · [[Proteomics and databases]]

*Source: BIO4 slide "Excursion: Sequence alignment algorithms", quiz W4*
