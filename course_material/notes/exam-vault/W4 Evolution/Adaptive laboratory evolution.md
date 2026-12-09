---
aliases: [ALE, Adaptive laboratory evolution, Lenski, Long-term evolution experiment, LTEE, Dallinger, Serial dilution, Chemostat, Genetic algorithms, Evolution as technology, Thermostable enzymes, Taq polymerase, Fitness landscape]
tags: [week4, concept]
---
# Adaptive laboratory evolution (ALE) & evolution as a technology

> **In one line:** **ALE** = grow microbes for **many generations under a chosen pressure**, then **sequence** the adapted strains, to **improve production strains** and **study adaptation**.

## Classic experiments
- **Dallinger (1880–1886):** slowly raised incubator temperature from 15 °C to **70 °C** over 7 years. The microbes adapted to 70 °C but **could no longer grow at 23 °C** (adaptation has trade-offs).
- **Lenski's long-term evolution experiment (LTEE, since 1988):**
  - **12 *E. coli* populations**; each day **1 % transferred** to fresh medium (serial dilution).
  - All 12 got **fitter**, grew faster, and had bigger cells.
  - Around **generation 31 500**, some evolved the ability to **use citrate** (a new carbon source).

## How ALE works
1. Choose a **selective pressure** (high temperature, toxic product, new substrate, low pH…).
2. Grow for **hundreds to thousands of generations**: **serial dilution** (batch transfers) or **chemostat** (continuous culture).
3. **Sequence** the evolved strains → find the beneficial mutations → put them into production strains (reverse engineering).
- **Why microbes?** Short generation time (~20 min), huge populations, easy to freeze "fossil records", cheap.
- **Uses:** tolerant/productive **industrial strains**, understanding adaptation and antibiotic resistance.

## Directed evolution (proteins) vs ALE (whole organisms)
- Directed evolution optimises **one protein** → [[Directed evolution and protein display]].
- **Stability** is crucial and can't be compromised too much. **Heat- and cold-adapted enzyme homologs** differ in temperature optimum and stability (e.g. **Taq polymerase** from *Thermus aquaticus* made [[PCR and sequencing|PCR]] possible).
- **Fitness landscapes vs neutral networks:** many mutations are neutral, so populations can drift along neutral paths to new peaks.

## Genetic algorithms (GAs)
- Evolution-inspired **optimisation algorithms**: a population of candidate solutions encoded as "chromosomes", **crossover + mutation + selection by a fitness function**.
- ✅ Good for **rugged landscapes** where gradient descent/hill climbing gets stuck in local optima.
- ❌ **Slow**; needs a good genetic representation and fitness function.

> [!tip] Exam answer
> Adaptive laboratory evolution means cultivating microorganisms for many generations under a defined selective pressure (by serial transfer or in a chemostat), so that fitter mutants take over. Sequencing the evolved strains reveals the beneficial mutations, which is used to improve industrial production strains and to study how adaptation works.

## Related
[[Mechanisms of evolution]] · [[Directed evolution and protein display]] · [[Exponential growth]] · [[Antibiotic resistance]]

*Source: BIO4 slides "Dallinger", "Lenski", "ALE", "Genetic algorithms"*
