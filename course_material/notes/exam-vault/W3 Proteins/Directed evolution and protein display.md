---
aliases: [Directed evolution, Rational design, Protein engineering, Phage display, Protein display, Display technologies, Frances Arnold, Computational enzyme design, Genotype-phenotype link, Panning]
tags: [week3, concept]
---
# Directed evolution, rational design & phage display

> **In one line:** **rational design** = change it on purpose using structure knowledge. **Directed evolution** = **random mutations + selection, repeated** (Frances Arnold, Nobel 2018). **Phage display** links **genotype to phenotype** so binders can be selected and sequenced.

## Rational design vs random variation
| | Rational design | Directed evolution |
|---|---|---|
| Needs | detailed **structure + mechanism** knowledge | only a good **screen/selection** |
| How | targeted mutations, often **computational** | **random mutagenesis** (error-prone PCR, shuffling) → screen → best variant → repeat |
| Good for | well-understood systems | complex properties nobody can predict |
- **New frontier:** **fully computational enzyme design**; experimental verification is still crucial.

## Directed evolution (cycle)
1. **Diversify:** make a library of random mutants.
2. **Express** the variants.
3. **Screen/select** for the desired function (activity, stability, affinity).
4. Take the best → **repeat** for several rounds.
- Improves: catalytic activity (also on non-natural substrates), **stability**, affinity, enantioselectivity.
- Most mutations are **neutral or harmful**, and **stability must be maintained** (destabilising mutations limit evolvability; a stable start protein tolerates more mutations).
- Library-size maths → [[Sequence space and mutant libraries]].

## Protein display technologies (phage display)
- **Problem:** after selection, you can't easily read a protein's sequence (proteins are the end of the central dogma; DNA sequencing is cheap).
- **Idea:** **physically link genotype and phenotype**: the phage **carries the gene** inside and **displays the protein** on its surface.
- **Panning cycle:** bind to immobilised target → **wash** away non-binders → **elute** binders → **amplify** in bacteria → repeat → **sequence** the winners.
- **Used mostly for:** selecting **antibodies, nanobodies and other binders** (Nobel 2018: G. Smith & G. Winter, with F. Arnold). Other formats: yeast display, ribosome display, mRNA display.

## Exercise 5 answers (design problems)
- **5a faster lipase at room temperature (Novonesis):** **directed evolution**: random mutant library → screen activity at low temperature on fat stains → iterate; keep stability. (Rational design if the structure and mechanism are well known.)
- **5b antibody binding insulin at pH 4 (Novo Nordisk):** start from the pH-7 binder, make a **mutant library of the binding region**, use **phage display** with **binding/washing at pH 4** → select, amplify, repeat, sequence.

## Related
[[Enzymes and energy landscapes]] · [[Antibodies and nanobodies]] · [[Sequence space and mutant libraries]] · [[Adaptive laboratory evolution]] · [[AlphaFold and structure prediction]]

*Source: BIO3 slides "Rational design vs random variation", "Protein display technologies", Exercise 5*
