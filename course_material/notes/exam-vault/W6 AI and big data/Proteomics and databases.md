---
aliases: [Protein databases, PDB, Protein Data Bank, UniProt, AlphaFold DB, GenBank, BLAST, NCBI Taxonomy, Biological databases, Mass spectrometry data]
tags: [week6, concept]
---
# Proteomics data & biological databases

> **In one line:** **PDB = experimental 3D protein structures** (the standard source for AI structure models). **Proteomics data = mass spectrometry**, which needs AI/big-data analysis.

## Databases & tools (know which is which!)
| Name | What it holds | Type |
|---|---|---|
| **PDB (Protein Data Bank)** | **experimentally determined 3D structures** (X-ray, cryo-EM, NMR) → **used for AI structure modelling** | structures |
| **AlphaFold DB** / **UniProt** | ~200 million **predicted** structures; UniProt = protein **sequences + function annotations** | predicted structures / sequences |
| **GenBank** | **nucleotide (DNA) sequences** | sequences |
| **NCBI Taxonomy** | **classification of organisms** | taxonomy |
| **BLAST** | a **search tool** to find similar sequences (alignment), *not* a database | tool |
| antiSMASH | finds antibiotic biosynthetic gene clusters → [[Antibiotic resistance]] | tool |

> [!warning] Trap
> "Which database is used for protein structures for AI modelling?" → **PDB** (not GenBank, NCBI Taxonomy or BLAST).

## Proteomics
- Identify and quantify proteins in complex mixtures, mostly by **mass spectrometry (m/z)** → [[Peptide mass and charge]], [[Protein production]].
- **Mass-spectrometry data** is the proteomics data type that **requires AI and big-data techniques** (huge, noisy spectra matched against databases).
- Bias: databases favour well-studied proteins → models may miss rare ones → [[Big data in biology]].

## Related
[[AlphaFold and structure prediction]] · [[Big data in biology]] · [[Sequence alignment and phylogenetic trees]] (BLAST-type alignment)

*Source: BIO M06 slides, official example question 5*
