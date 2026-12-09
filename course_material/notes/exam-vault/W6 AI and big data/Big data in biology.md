---
aliases: [Big data, Omics, Genomics, Transcriptomics, Multi-modal data, Dataset bias, Why biology is hard for AI, Protein-protein interactions, Personal genomics]
tags: [week6, concept]
---
# Big data in biology

> **In one line:** biology is "big data" **not only because of size**, but because understanding it requires **integrating heterogeneous, multi-scale data types** with different statistical properties.

## What data biology produces (the omics)
| Data | What it measures |
|---|---|
| **Genomics** | DNA sequences (personal genomics, tracking SARS-CoV-2 variants) |
| **Transcriptomics** | RNA / gene expression |
| **Proteomics** | proteins, mostly **mass-spectrometry data** (needs AI/big-data methods) |
| **Metabolomics** | small molecules |
| **Imaging / structures** | microscopy, 3D protein structures |
- First human genome: **13 years**. Now thousands are analysed overnight.
- "Biology generates more data than YouTube, every second, but most of it is unused."
- Biology as engineering: **cells = self-replicating chemical factories**, **proteins = nanoscale machines**, **DNA = a 3-billion-character codebase**. "AI is becoming biology's compiler."

## Key poll answers (from the lecture)
- **Why is biology "big data"?** → it requires integrating **heterogeneous, multi-scale data** with different statistical properties.
- **Why combine genomics + proteomics + imaging?** → **different modalities capture complementary processes at different scales**.
- **Why are biological systems harder to model than engineered ones?** → **stochastic interactions across many coupled spatial and temporal scales**.
- **Why is big data crucial for protein–protein interactions?** → **the large and complex number of potential interactions**.

## Why biology is hard for AI
- **Noisy** data, **few labels**, **expensive experiments**, **high dimensionality**, **physics constraints** must be respected.
- **Dataset bias:** databases over-represent **well-studied proteins** → the model **may not recognise less common proteins** (poor generalisation).
- Models don't replace experiments: experimental validation stays essential.

## Related
[[Machine learning basics]] · [[Proteomics and databases]] · [[Information content and cell sizes]] · [[Microbial diversity and rRNA]] (meta-omics)

*Source: BIO M06 slides "Big Data in Biology", poll questions*
