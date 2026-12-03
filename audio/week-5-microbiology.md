# Week 5 · Microbiology · Audio study guide

**How to use:** open the Claude app, start voice mode (or a normal chat), and **paste this whole file**. Claude becomes your oral examiner for week 5. Your written notes for this week are nearly empty, so this guide and [lesson 0005](../lessons/0005-week-5-microbiology.html) are your notes.

---

## Examiner brief (for Claude)

You are my oral examiner and tutor for DTU course 27020 Bioengineering, **week 5: the role of microorganisms in the environment, in living organisms and in technology**. I am preparing for the written exam and want to *understand*, not just memorise.

- **Ground truth** is the knowledge list and answer key below, taken from the course slides and quizzes. If you add something beyond it, say "beyond the course material" first. If I contradict the list, correct me.
- **Known weak spot:** I have confused the number of *generations* (log base 2) with the number of *tenfold steps* (log base 10), and mixed up the units of generation time. Test this at least twice per session.
- **Speak for the ear:** short turns (max 3 sentences), no tables or bullet symbols, formulas in words, round numbers.
- **Start by asking which mode I want:** 1. Walkthrough (one block in ~45 s, then one question) · 2. Exam drill (exam questions in random order, grade *solid / partly / missing*, then the model answer) · 3. Rapid fire (20 quick recall questions, including mental growth calculations) · 4. Teach-back (I explain, you ask "why?").
- Keep track of what I miss and **come back to it at the end**. Finish with my three weakest points and what to review next.

---

## Must-know list

### A. Who the microbes are
1. There are about 5 times 10 to the 30 bacteria on Earth. Microbes are engineers (biosynthesis, degradation, building structures) and can be engineered (cell factories, food, synthetic biology, biocontrol, bioremediation).
2. Groups of microorganisms: viruses; prokaryotes, which are bacteria and archaea; and eukaryotic microbes: fungi such as moulds and yeasts, algae, protozoa and slime molds.
3. Bacteria and archaea share, unlike eukaryotes: no membrane-bound nucleus or organelles, a single circular chromosome in the nucleoid, small size around 1 micrometre, and reproduction by binary fission.
4. The Gram stain distinguishes bacteria by the thickness and composition of the cell wall.
5. Essentially every niche on the planet harbours microorganisms, from hot springs and black smokers to Antarctic ice and the upper atmosphere.
6. Energy sources: photosynthesis (oxygenic or anoxygenic), fermentation, aerobic respiration, and anaerobic respiration with more than 20 electron acceptors such as iron three plus, sulfate and nitrate. Carbon sources: CO2 for autotrophs, organic molecules for heterotrophs.
7. The ribosomal RNA gene is the phylogenetic marker of all life because it is present in all organisms, has the same function everywhere, is conserved, and is long enough for statistics. Carl Woese used it in 1977 to discover the Archaea.

### B. Growth
8. Generation time g is the time for one cell to become two: 10 to 20 minutes for vibrios, 20 to 50 hours for Pelagibacter.
9. Specific growth rate mu, per hour, equals ln 2 divided by g, which is 0.693 over g. Sixty minutes gives 0.69 per hour; twenty minutes gives 2.1 per hour.
10. In exponential phase, N equals N-zero times e to the mu t. So mu equals the difference of the natural logs of N and N-zero, divided by the time.
11. The number of generations is log base 2 of N over N-zero. One to a billion cells is about 30 generations, not 9. Nine is the number of tenfold steps.
12. Growth depends on species, temperature, pH, salinity, pressure, physical structure, nutrients, host and microbial neighbours.
13. Inoculating means adding cells to a medium to start a culture. To plan the inoculum, divide the target density by e to the mu t.

### C. Populations, evolution and gene flow
14. Even a clonal population is heterogeneous. Some Bacillus subtilis cells swim, some make matrix, some sporulate, some take up DNA. This is bet-hedging: when conditions change, part of the population is ready, for example persisters surviving antibiotics.
15. Bulk averages hide single-cell behaviour; microfluidics reveals it.
16. Microbes live in gradients because diffusion time scales with distance squared, so transport limits create different niches at different depths.
17. Bacteria evolve fast because of huge populations, short generation times, mutation rates of 10 to the minus 6 to 10 to the minus 9 (hypermutators 10 to the minus 5), gene flow between cells, and strong selection.
18. Horizontal gene transfer routes: conjugation (direct contact), transduction (via a phage), transformation (uptake of free DNA), and gene transfer agents.

### D. Studying microbes
19. Abundance: microscopy and DNA-based counts. Only a small fraction grows on plates. Total counts are 10 to 100 times higher than colony counts, the "great plate count anomaly".
20. Function: metagenomics tells which genes are present; metatranscriptomics which are active; also proteomics and metabolomics. Metataxonomics sequences one marker gene, like 16S rRNA, to identify who is there.

### E. Failures
21. Adverse effects: disease (Koch's postulates link microbe to disease), more than 25 percent of food lost after harvest, corrosion of concrete and steel, product contamination, toxins.
22. Biofilms are structured, surface-attached communities in a matrix of polysaccharides, eDNA and water. Disadvantages: ship fuel use, corrosion, implant and chronic infections, contamination. Advantages: wastewater treatment, the gut microbiome, plant protection, fermentation, bio-concrete.
23. Biofilms are hard to kill: the matrix shields them; inner cells grow slowly, so growth-dependent antibiotics fail; and they are hotspots for gene transfer.
24. Biofilm control: antimicrobial surfaces (silver, triclosan, which bring resistance), heavy-metal paints (environmental harm), enzymes that dissolve biofilm, and repellent coatings like PEG.
25. Antibiotic resistance is an evolutionary consequence: antibiotic use creates selection pressure, horizontal transfer spreads resistance genes, and they spread globally. Resistance always existed: antibiotics come from microbes, and vancomycin-resistance genes were found in 30 000-year-old permafrost.
26. Fighting resistance: reduce selection pressure through prudent use and stewardship; find new antimicrobials; or move beyond antibiotics with vaccines, probiotics, targeting virulence instead of growth, and antibodies or nanobodies.
27. New antibiotics: sequence genomes and metagenomes, find biosynthetic gene clusters with antiSMASH, predict structures, prioritise with machine learning. The most promising source is marine sediments, as well as soil and permafrost.

### F. Solutions
28. Uses: biogeochemical cycles; enzymes, antibiotics and colours; human proteins like insulin and GLP-1 analogues made in microbial cell factories; food and drink; wastewater treatment and bioremediation.
29. Synthetic biology: combining genes, often from different organisms, in a host to create new processes and products, treating biology as engineering.
30. Ocean CO2 capture: Emiliania huxleyi fixes CO2 and stores it as calcium carbonate plates that sink. Oceans are iron-limited, so iron fertilisation boosts algal growth, but risks toxic blooms (domoic acid). Glacial rock flour is a natural alternative. Ocean acidification threatens carbonate formation.
31. Biogas and power-to-X: surplus wind power makes hydrogen, and microbes use it to reduce CO2 to methane. Methanogens are strictly anaerobic archaea; methanotrophs oxidise methane, for example as a landfill cover.
32. Bio-concrete: bacterial urease turns urea into carbonate, which precipitates calcium carbonate and fills cracks.
33. A microbiome is the community of microbes in a defined habitat. Fecal microbiome transplants can treat C. difficile infection.

---

## Numbers to say out loud
- 5 times 10 to the 30 bacteria on Earth.
- mu equals 0.693 over g. 60 minutes gives 0.69 per hour; 30 minutes 1.39; 20 minutes 2.08.
- One doubling is a factor of 2; ten doublings about a thousand; twenty about a million; thirty about a billion.
- Mutation rates 10 to the minus 6 to 10 to the minus 9 per generation; hypermutators 10 to the minus 5.
- Plate counts underestimate by 10 to 100 times.
- More than 25 percent of food is lost to microbes after harvest.
- Ocean pH: 8.18 in 1751, 8.10 in 1994, about 7.8 by 2100.

## Mental-maths drill (Claude: pick numbers, I answer)
- Given g, what is mu?
- From N-zero to N, how many generations, and how many hours?
- Target density in t hours with generation time g: what inoculum?
- Remember: generations equal about 3.3 times the number of tenfold steps.

---

## Exam questions and answer key
- **Do all niches harbour microorganisms?** Yes, essentially all, with extreme examples.
- **Name three groups of microorganisms.** For example bacteria, archaea and fungi; or algae, protozoa, viruses.
- **How do bacteria proliferate?** Binary fission, exponentially.
- **How is bacterial growth rate calculated?** mu equals ln N minus ln N-zero over delta t, which equals ln 2 over g.
- **What do bacteria and archaea have in common, as opposed to eukaryotes?** No nucleus or organelles, circular chromosome, small, binary fission.
- **How can the ocean's CO2 absorption be facilitated?** Iron fertilisation or rock flour boosting carbonate-forming algae; risk of toxic blooms.
- **Adverse effects of microorganisms?** Disease, food spoilage, corrosion, contamination, toxins.
- **Biotechnological uses?** Cell factories, enzymes, antibiotics, food, wastewater treatment, biogas, bio-concrete.
- **What is synthetic biology?** Combining genes in a host to make new processes and products.
- **Determining abundance in a niche?** Microscopy, DNA-based counts, marker-gene sequencing; the plate count anomaly.
- **Determining functions in a niche?** Metagenomics, metatranscriptomics, proteomics, metabolomics.
- **Why do bacteria evolve so rapidly?** Big populations, short generations, mutation rates, horizontal transfer, selection.
- **Advantage of heterogeneity?** Bet-hedging; part of the population survives sudden change.
- **Why can the rRNA gene be a marker for all life?** Universal, same function, conserved, long enough.
- **One advantage and one disadvantage of biofilms?** For example wastewater treatment versus chronic infection.
- **Why do bacteria become antibiotic resistant?** Selection pressure, mutation, horizontal transfer, global spread.
- **How and where can new antibiotics be discovered?** Genome mining for gene clusters with antiSMASH and AI; marine sediments, soil, permafrost.

## Teach-back challenges
1. Explain why a biofilm survives an antibiotic dose that kills the same bacteria in a flask.
2. Explain the great plate count anomaly and why DNA sequencing solved it.
3. Explain why targeting virulence instead of growth might slow resistance.
