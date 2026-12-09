---
aliases: [Start, Index, MOC, Map of content, Bioengineering exam vault]
tags: [index]
---
# 🧬 27020 Bioengineering: exam vault

> **How to use this in the 2-hour exam**
> 1. **`Ctrl/Cmd + O`** (Quick switcher) → type a keyword (e.g. *osmotic*, *ORF*, *lac*, *overfitting*). Aliases make most synonyms work.
> 2. **`Ctrl/Cmd + Shift + F`** (Search) → full-text search across every note.
> 3. **Calculation?** → [[Formula Index]] (every formula + variables + example).
> 4. **Exam question from the official lists?** → [[Exam Question Index]] (each question → the note that answers it).
> 5. **Don't know where a word lives?** → [[Keyword Index]] (A–Z).
> 6. Every note ends with **Related** links. Follow them for connected topics.

## Weeks
| Week | Overview | The quantitative part |
|---|---|---|
| **W1 Physics of life** | [[W1 Overview]] | diffusion, osmotic pressure, laminar flow, capillarity, membrane capacitor, ATP |
| **W2 DNA & information** | [[W2 Overview]] | codon table, ORFs, sequence space, bits/bytes, PCR, cell sizes |
| **W3 Proteins** | [[W3 Overview]] | rate vs barrier, polymer stretching, folding entropy, peptide mass/charge, HP, libraries, antivenom |
| **W4 Evolution** | [[W4 Overview]] | effect of mutations on the protein (translate before/after) |
| **W5 Microbiology** | [[W5 Overview]] | growth rate, generation time, exponential growth |
| **W6 AI & big data** | [[W6 Overview]] | none: multiple choice → [[W6 official exam questions]] |

## Quick reference
- [[Constants]]: all constants + unit conversions
- [[Genetic code and codon table]]: codon table + codons per amino acid
- [[Amino acids]]: 20 amino acids, classes, HP, charges, masses
- [[Exam calculation checklist]]: units, traps, sanity numbers

## Exam aids in the repo
- Python library `src/` (`Constants`, `Converter`: SI prefixes, kcal↔kJ, time units, `concentration_to_bar` for Π = cRT).
- Solved exercises: `week_1.ipynb`, `week_2.ipynb`, `week_3.ipynb`, `week_5.ipynb`. ⚠️ Two known slips are flagged in [[Information content and cell sizes]] (W2 Q4a) and [[Exponential growth]] (W5 Q4).

## Course map (how the weeks connect)
```
W1 physics (energy, transport) ──► W2 information (DNA→RNA→protein)
        │                                   │
        ▼                                   ▼
   membranes, ATP ◄──────────── W3 proteins (fold, catalyse, bind)
                                            │
                         W4 evolution (mutation + selection, viruses, ecology)
                                            │
                         W5 microbes (growth, resistance, biotech)
                                            │
                         W6 AI (data → prediction → design)
```
