# AGENTS.md

This repository is my personal study workspace for the DTU course **27020 Bioengineering
(Polytechnical Foundation)**, autumn 2026. All of the course material lives here.

## The goal of this repository

The goal is to help me **pass the exam and learn bioengineering properly, without cheating**.
Nothing here should be used to break exam rules. The repository should make me better
prepared and help me understand the material. It is not a way around understanding it.

Everything an agent does here should serve that goal. In practice that means building up:

1. **Clear, easy-to-look-up formulas.** The compendium should give each formula its
   symbols, units, and when it applies, so I can find it fast.
2. **Well-structured notes.** Short notes organised by topic that explain the concepts
   and answer the "possible exam questions" lists.
3. **Good Python tools.** A small, well-documented library in `src/` that I can bring to
   the exam (where aids are allowed) and use to solve the standard exercise types quickly
   and correctly.
4. **Learning support.** Explanations, worked examples, self-tests, and directives that
   help me understand *why* something is true. Handing me answers is not the point.

> Status: this file only describes the goal and layout. The formulas, notes, and library
> are still mostly empty and will be built up over time. Do not assume they are complete.

## Repository layout

| Path | What it is |
|------|------------|
| `course_material/knowlede_from_course/week_N/` | **The original course material** for each week: lecture slides (PDF/PPTX), exercise sheets, the official "list of possible exam questions", and `QUIZ.md` (my answered preparation/recap quizzes). This is the source of truth. |
| `course_material/markdowns/` | Markdown conversions of some of the PDFs (weeks 1–2 so far), made with `scripts/pdf_to_markdown.py`. They are easier for agents to read. |
| `course_material/kompendium/` | **The compendium**: a LaTeX document (`bio_engineering.tex` → `.pdf`) for short formulas, key facts, definitions, and constants. It is currently a template. |
| `course_material/notes/bio-notes/` | My own lecture notes (an Obsidian vault, one file per week). They are incomplete. |
| `week_1.ipynb`, `week_2.ipynb`, `week_3.ipynb`, `week_5.ipynb` | **Notebooks with my solutions to the weekly exercises** (Q1, Q2, ... per week). |
| `week_9.ipynb`, `drop_probability.ipynb` | Project/pitch work (spiking neural network, prosthetic-hand drop probability). These are not weekly exercises. |
| `src/` | **The exam library**: Python helpers to take to the exam. Right now it holds `Constants` (physical constants, water properties) and `Converter` (unit and SI-prefix conversion). |
| `scripts/` | Utility scripts (PDF → Markdown conversion). |
| `.agents/skills/teach/` | A "teach" skill for running structured, multi-session lessons. |
| `lessons/`, `audio/`, `reference/`, `assets/` | **Teaching workspace.** Per week: an interactive HTML lesson (`lessons/`) and an audio guide to paste into Claude voice mode (`audio/`). Start at `reference/course-map.html`. Shared components live in `assets/`. |
| `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/` | Teaching state: why I'm learning, trusted sources, teaching preferences, and what I've demonstrably learned (read these before teaching). |

The environment is managed with `uv` (Python 3.11; numpy/sympy/pandas/matplotlib).

## Topics covered in the course

Each week has an official list of possible exam questions in its `knowlede_from_course`
folder. Those lists define what the exam can test. The quantitative items are the ones
the library and compendium should cover.

- **Week 1: Physics of life.** Requirements and characteristics of life, why water matters,
  energy and ATP (stoichiometry of energy conversion), dissipative structures, RNA world.
  *Quantitative:* diffusion, osmotic/turgor pressure, laminar pressure-driven flow,
  capillarity, electrostatic potential and energy of charge separation.
- **Week 2: Information in biology / DNA.** Genotype vs. phenotype, central dogma, DNA
  structure and compaction (histones/chromatin), replication, PCR, sequencing, synthetic
  biology. *Quantitative:* combinatorial sequence diversity, translating with the genetic
  code, counting (open) reading frames, alternative genetic codes, information content of
  DNA, sizes of genome, transcriptome, proteome, and metabolome.
- **Week 3: Proteins.** Protein structure levels, amino acid classes, folding and the
  folding problem, intrinsically disordered proteins, misfolding diseases, allostery,
  voltage-gated ion channels, enzymes, directed evolution, antibodies, protein production.
  *Quantitative:* sequence-space size, enzymatic energy landscapes, stoichiometry of binding
  and conversion, entropic polymer stretching forces, folding entropy vs. size, peptide
  molecular weight and charge, HP-sequence conversion.
- **Week 4: Evolution.** Phylogenetic trees from sequence alignment (Needleman-Wunsch),
  LUCA, conditions for evolution, alleles and the gene pool, mutagens and mutations, gene
  duplication, horizontal gene transfer, GWAS, adaptive laboratory evolution, convergent
  evolution, viruses (lytic/lysogenic, retroviruses), human impact on biomass, gene drives,
  de-extinction. *Quantitative:* effects of nucleotide changes on protein sequence and
  properties.
- **Week 5: Microbiology.** Microbes in the environment, in organisms, and in technology:
  prokaryotes vs. eukaryotes, growth and binary fission, rRNA as a phylogenetic marker,
  biofilms, antibiotic resistance, biotechnological uses, synthetic biology.
  *Quantitative:* bacterial growth rate, generation time, and exponential growth.
- **Week 6: AI and big data in biology.** AI/ML/DL basics (supervised, unsupervised,
  reinforcement learning, neural networks, overfitting, train/test splits, transfer
  learning), AlphaFold and protein structure prediction, proteomics data, protein
  databases (e.g. PDB), dataset bias.

## Directives for agents

- **Learning first.** When I ask about a problem, help me understand the method. Point to
  the relevant formula or concept, and show worked steps when useful. If I ask to be
  taught or quizzed, don't just hand me the final answer.
- **No cheating.** Never help with anything that breaks the exam rules or academic
  integrity. Exam preparation and allowed aids are fine.
- **Ground everything in the course material.** Use the slides, exercise sheets, and exam
  question lists in `course_material/knowlede_from_course/` as the source of truth. Use
  the course's notation, constants, and conventions, and point to the source when you can.
- **Look-up speed matters.** Formulas and notes should be short, consistent, and organised
  by topic and week. State units and validity conditions explicitly.
- **Library code should be exam-ready.** Write simple, well-named functions with docstrings
  that give the formula, units, and an example. Check results against the solved exercises
  in the week notebooks.
- **Flag uncertainty.** If something isn't covered by the material, or my notes or
  solutions look wrong, say so instead of guessing.
