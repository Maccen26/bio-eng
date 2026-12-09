---
aliases: [Antibiotics, Antibiotic, Resistance, AMR, Antimicrobial resistance, New antibiotics, Antibiotic discovery, antiSMASH, Biosynthetic gene clusters, BGC, Genome mining, Vancomycin, MRSA, Stewardship, Virulence]
tags: [week5, concept]
---
# Antibiotic resistance & discovering new antibiotics

> **In one line:** resistance is an **evolutionary consequence**: antibiotic use = **selection pressure**, **HGT** spreads resistance genes, and they spread **globally**. Resistance is **ancient**, because antibiotics come from microbes.

## Why do bacteria become resistant? ⭐
1. **Mutations** arise randomly (10⁻⁶–10⁻⁹ per generation) in huge populations.
2. **Antibiotic use = selection pressure** → resistant cells survive and take over (fast, see [[Exponential growth]]).
3. **Horizontal gene transfer** (conjugation of plasmids, transduction, transformation) **spreads resistance genes**, even between species.
4. **Global spread** via travel, farming, wastewater.
- Every new antibiotic class has been followed by reported resistance (timeline slide).

## Resistance is ancient
- Antibiotics are **made by microbes** (e.g. soil Actinobacteria) to compete → resistance genes **co-evolved over millions of years**.
- **Vancomycin-resistance genes (vanHAX)** were found in **30 000-year-old permafrost** (checked with PCR + 16S rRNA analysis).
- Vancomycin: from soil Actinobacteria; treats **MRSA** and *C. difficile*; blocks cell-wall synthesis in Gram-positives.

## Fighting resistance (3 strategies)
1. **Reduce selection pressure:** prudent use, **stewardship**, regulation.
2. **Discover/design new antimicrobials:** genome mining (BGCs, antiSMASH), ML/AI.
3. **Move beyond classical antibiotics:** **vaccines**, **probiotics**, **phage therapy** (→ [[Viruses]]), **targeting virulence instead of growth** (less selection pressure), **antibodies/nanobodies** (→ [[Antibodies and nanobodies]]).

## How and where to discover new antibiotics ⭐
**How (genome-driven discovery):**
1. **Sequence** genomes (genomics) and environmental samples (**metagenomics**).
2. **Find biosynthetic gene clusters (BGCs)**: antibiotic-making genes cluster together and have **conserved domains** → search with **antiSMASH** (profile hidden Markov models; also PFAM, BAGEL).
3. **Predict chemical structures**; 70–90 % of BGC chemistry is still unknown.
4. **Prioritise with machine learning/AI**; check with mass spectrometry (molecular networking, GNPS); synthesise and test.
**Where:** **marine sediments** (highest biosynthetic potential: "go sailing"), **soil**, **permafrost**, extreme environments; also uncultured microbes (→ [[Microbial diversity and rRNA]]).

> [!tip] Exam answer
> Bacteria become resistant because antibiotic use selects for the rare mutants or gene carriers that survive, and resistance genes spread rapidly through horizontal gene transfer (e.g. plasmid conjugation) and globally. New antibiotics can be found by sequencing genomes and metagenomes from environments like marine sediments, soil and permafrost, finding biosynthetic gene clusters with tools like antiSMASH, and prioritising candidates with machine learning.

## Related
[[Microbial evolution and heterogeneity]] · [[Biofilms]] · [[Sources of genetic variation]] · [[Machine learning basics]]

*Source: BIO5 microbes slides "Antibiotic resistance crisis" → "Discovering novel antibiotics", quiz W5*
