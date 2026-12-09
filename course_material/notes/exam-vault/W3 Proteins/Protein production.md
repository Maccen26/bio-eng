---
aliases: [Protein synthesis, Recombinant production, Chemical synthesis, Solid-phase peptide synthesis, Peptide synthesis yield, Genetic code expansion, Amber codon, Proteomics, Mass spectrometry, Protein degradation, Ubiquitin, Proteasome, PROTAC, PROTACs]
tags: [week3, concept, formula, calculation]
---
# Making, analysing & degrading proteins

> **In one line:** **recombinant** = complex and pure but limited to 20 aa. **Chemical** = short peptides, non-natural aa OK, yield falls as **0.99ⁿ**. **Proteomics = mass spectrometry.** **Ubiquitin → proteasome** (PROTACs hijack this).

## Chemical vs recombinant (ribosomal) production
| | Chemical (solid-phase) synthesis | Recombinant (cells: *E. coli*, yeast, CHO) |
|---|---|---|
| Size | **peptides, small proteins** only | **arbitrarily complex** proteins |
| Purity | often **low** (errors accumulate) | **high** (ribosome error 1 in 10⁴) |
| Non-natural amino acids | ✅ **easy** | ❌ limited (→ genetic code expansion) |
| Modifications | chemistry | depends on host (eukaryotes do glycosylation) |

## Formula: peptide synthesis yield
$$Y = p^{\,n}\quad(p\approx0.99) \qquad N_{species}\le 2^{n}$$
| Symbol | Meaning |
|---|---|
| Y | fraction of correct full-length peptide |
| p | yield per coupling step (99 %) |
| n | number of couplings |
| 2ⁿ | possible species (each coupling succeeds or fails) |
**Example (Exercise 6b):** Y > 0.5 → n < ln 0.5 / ln 0.99 = **68.97** → **n = 68**; species ≤ 2⁶⁸ ≈ **3·10²⁰**.

## Genetic code expansion
- Being limited to 20 amino acids limits synthetic biology.
- **Reassign a redundant codon**, usually the **rarest: the amber stop codon UAG** (0.03 % in *E. coli*, ~300×/genome), using an **orthogonal tRNA + aminoacyl-tRNA synthetase** pair → a **non-natural amino acid** is built in.
- Also tried: extra bases/base pairs, new nucleic-acid chemistry.

## Proteomics
- **Identify and quantify all proteins in a complex mixture**, mostly by **mass spectrometry (MS)**, which measures **m/z** (→ [[Peptide mass and charge]]).
- Proteins are digested to peptides; spectra are **matched against databases**; new sequences can be built up from fragments (de novo).
- MS may replace antibody-based Western blots. More: [[Proteomics and databases]].
- Historical note: protein sequencing came first (Nobel 1958), but DNA sequencing (1980) is now far cheaper.

## Protein degradation & drugs
- End of a protein's life: tagged with several copies of **ubiquitin** (a small protein) → degraded by the **proteasome** (a large molecular machine) → **amino acids recycled**.
- **PROTACs** (proteolysis-targeting chimeras): **bifunctional small molecules** that bind the **target protein** *and* a **ubiquitinating enzyme (E3 ligase)** → the target is tagged and destroyed.
- In **clinical trials, mostly against cancer** (cancer cells have a different protein pattern). Can target "undruggable" proteins.

## Related
[[Central dogma]] · [[Sequence space and mutant libraries]] · [[Synthetic biology and microbial biotechnology]] · [[Genetic engineering and CRISPR]]

*Source: BIO3 slides "How to make proteins", "Genetic code expansion", "Proteomics", "PROTAC", Exercise 6b*
