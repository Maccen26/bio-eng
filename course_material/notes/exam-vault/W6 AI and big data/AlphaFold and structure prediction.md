---
aliases: [AlphaFold, Protein structure prediction, Structure prediction, RFdiffusion, De novo protein design, Protein design, AlphaGenome, David Baker, AI ethics, Snakebite binders, CAR T cells, pMHC]
tags: [week6, concept]
---
# AlphaFold, structure prediction & AI protein design

> **In one line:** the challenge is **predicting the 3D arrangement of amino acids from the sequence**. **AlphaFold (DeepMind)** cracked it. **RFdiffusion** goes the other way: **designing new proteins from scratch**.

## The structure-prediction problem
- **Goal:** sequence → **3D structure** (not the sequence itself, not covalent bonds).
- **Why historically hard:** folding is governed by **complex non-local atomic interactions** that create a **vast conformational search space** (→ Levinthal, [[Protein folding]]).

## AlphaFold
- **DeepMind's breakthrough in protein folding (structure) prediction** (Nobel Prize in Chemistry 2024, with D. Baker).
- Learns from **experimental structures in the PDB** + sequence alignments; uses attention/transformer-type networks.
- **~200 million predicted structures**, free via **UniProt / the AlphaFold Protein Structure Database**.
- Its success suggests that **statistical learning from large structural datasets can capture implicit physical constraints** (it doesn't make physics useless).
- **Knowing a 3D structure most directly enables the rational design of molecules that target specific binding interfaces** (drugs, binders).

## De novo protein design (RFdiffusion)
- **RFdiffusion** (David Baker) = **structure-prediction network + denoising diffusion** → generates **new protein backbones/binders from scratch** (→ [[Deep learning architectures]]).
- **DTU examples (T. Jenkins):**
  - **De novo binders that neutralise snake-venom 3-finger toxins**, protecting mice (Nature 2025) → cheaper antivenom (see [[Antibodies and nanobodies]]).
  - **Binders that target intracellular cancer antigens shown on MHC (pMHC)** → guide **CAR T cells** to kill cancer cells (Science 2025).
  - Also: bioweapon defence, cell differentiation, detergents, cheese maturation.

## AlphaGenome (learning the language of DNA)
- Genome = 3 billion letters; **only ~2 % codes for proteins**; the rest controls **when and where** genes are expressed and is hard to interpret.
- AlphaGenome **predicts gene expression from DNA**, **interprets disease mutations**, **finds regulatory elements**, speeds up synthetic biology.
- "If AlphaFold solves protein physics, AlphaGenome helps decode biological operating systems."

## Ethics & future
- **Risks:** AI-designed pathogens/toxins (biosecurity), **data privacy**, **bias** in medical AI, unequal **access**.
- **Next 10 years:** AI-designed drugs, personalised medicine, digital cell twins, autonomous labs.

## Related
[[Protein folding]] · [[Protein structure levels]] · [[Deep learning architectures]] · [[Proteomics and databases]] · [[Directed evolution and protein display]]

*Source: BIO M06 slides "Protein structure prediction", "RFdiffusion", "AlphaGenome", "Ethical & Societal Challenges"*
