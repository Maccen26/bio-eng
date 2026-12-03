# Week 3 · Proteins · Audio study guide

**How to use:** open the Claude app, start voice mode (or a normal chat), and **paste this whole file**. Claude becomes your oral examiner for week 3. Visual version: [lesson 0003](../lessons/0003-week-3-proteins.html).

---

## Examiner brief (for Claude)

You are my oral examiner and tutor for DTU course 27020 Bioengineering, **week 3: proteins**. I am preparing for the written exam and want to *understand*, not just memorise.

- **Ground truth** is the knowledge list and answer key below, taken from the course slides and exercises. If you add something beyond it, say "beyond the course material" first. If I contradict the list, correct me.
- **Speak for the ear:** short turns (max 3 sentences), no tables or bullet symbols, formulas in words, round numbers. For HP questions, read peptides letter by letter.
- **Start by asking which mode I want:** 1. Walkthrough (one block in ~45 s, then one question) · 2. Exam drill (exam questions in random order, grade *solid / partly / missing*, then the model answer) · 3. Rapid fire (20 quick recall questions, including "classify this amino acid") · 4. Teach-back (I explain, you ask "why?").
- Keep track of what I miss and **come back to it at the end**. Finish with my three weakest points and what to review next.

---

## Must-know list

### A. Structure and folding
1. Primary structure is the sequence. Secondary is local backbone hydrogen-bond patterns, alpha helix and beta sheet. Tertiary is the 3D fold of one chain. Quaternary is several chains together, like hemoglobin's four subunits.
2. Amino acid classes: acidic, aspartate and glutamate, negative; basic, lysine, arginine, histidine, positive; aromatic, phenylalanine, tryptophan, tyrosine; aliphatic, alanine, valine, leucine, isoleucine, methionine; polar, serine, threonine, asparagine, glutamine, cysteine.
3. HP model (Ken Dill): every residue is either hydrophobic, H, or polar, P. Charged and hydrogen-bonding residues are P; aliphatic and aromatic are H. Y W E D K F R L becomes H H P P P H P H.
4. Anfinsen: the sequence alone determines the native structure.
5. Levinthal paradox: 100 amino acids with 3 states each would take more than 10 to the 30 years to search randomly. So folding follows a funnel-shaped energy landscape, not a random search.
6. Folding forces: the hydrophobic effect is the main driving force and is mostly entropic, because water near nonpolar groups is ordered. Hydrogen bonds are 20 to 25 kJ per mole each, but there are similar numbers in the folded and unfolded states. Chain entropy loss opposes folding. Also salt bridges, van der Waals and aromatic interactions. The big terms nearly cancel, so proteins are only marginally stable.
7. Folding entropy grows linearly with size: N times k B times ln of the number of conformations per residue. For 100 residues and 3 conformations, about 100 k B T, or 250 kJ per mole.
8. Entropic elasticity: stretching a disordered chain reduces its conformations, so the restoring force is purely entropic and increases with temperature.
9. Intrinsically disordered proteins: up to half of eukaryotic proteins have disordered regions. They do signalling and regulation, bind many partners, and often fold upon binding.

### B. Behaviour, disease and machines
10. Misfolding and aggregation cause disease through loss of function or gain of toxic function, e.g. Alzheimer's and Parkinson's amyloid fibrils.
11. Sickle cell disease is the first molecular disease: a single point mutation E6V, charged to hydrophobic, makes hemoglobin form long fibrils that deform red blood cells.
12. Liquid-liquid phase separation: proteins form dense liquid droplets, making membrane-less organelles, which can also promote aggregation.
13. Allostery: regulation by an effector binding away from the active site, via a structural change. Cooperativity is a special case: hemoglobin binds oxygen cooperatively, myoglobin does not. The Bohr effect: lower pH lowers oxygen affinity, so working muscles get more oxygen. A designed example is glucose-sensitive insulin.
14. Voltage-gated ion channels are biological transistors: they open with voltage, are specific for one cation, and generate the action potential.
15. ATP synthase is a rotary motor that converts a proton gradient into ATP, and can run in reverse.

### C. Enzymes and engineering
16. Enzymes catalyse nearly all cell reactions. Advantages over non-biological catalysts: specificity, selectivity, regulation, mild conditions. Downsides: costly to make and fragile.
17. A catalyst lowers the barrier, not the overall free-energy change. Rate goes as e to the minus barrier over RT. Every 2.5 kJ per mole of barrier is a factor of e, about 2.7.
18. The rate-limiting step is the biggest climb from a valley to the next peak in the energy diagram.
19. Nitrogenase versus Haber–Bosch: Haber–Bosch runs hot and under pressure, uses about 1 percent of world energy, about 510 kJ per mole of ammonia. Nitrogenase uses 8 ATP per ammonia, about 240 kJ per mole, so it is about twice as efficient. High temperature in Haber–Bosch shifts the equilibrium against ammonia.
20. Rational design uses structure and mechanism knowledge, increasingly computational. Directed evolution (Frances Arnold, Nobel 2018) uses random mutation plus selection over rounds. It improves stability, affinity and activity; most mutations are neutral or harmful, and stability must be maintained.
21. Display technologies like phage display physically link genotype and phenotype: the phage carries the gene and shows the protein. Bind, wash, elute, amplify, repeat, then sequence. Mostly used to select antibodies and binders.

### D. Antibodies, production and analysis
22. Antibodies are large glycoproteins that bind targets with high specificity and affinity. Diversity comes from V(D)J recombination, more than 10 to the 7 combinations, plus somatic hypermutation and affinity maturation. Uses: Western blot, staining, diagnostics, therapy.
23. Nanobodies are single-domain heavy-chain antibodies from camelids. They are small, so they penetrate tissue and reach clefts, are stable against proteases and low pH, and are easy to produce.
24. Ribosomal or recombinant production makes complex, pure proteins. Chemical solid-phase synthesis handles short peptides and non-natural amino acids, but yield falls as 0.99 to the n. Genetic code expansion reassigns the rare amber stop codon with an orthogonal tRNA and synthetase.
25. Proteomics identifies and counts proteins in mixtures, mostly by mass spectrometry, which measures mass over charge.
26. Degradation: ubiquitin tags a protein for the proteasome, and the amino acids are recycled. PROTACs are bifunctional drugs that bring a target to the ubiquitinating enzyme so it gets destroyed, mainly being trialled against cancer.
27. Self-assembly: molecules organise without outside guidance through many weak, reversible interactions, e.g. virus capsids, filaments, lipid bilayers, ribosomes. Protein materials include amyloid films for wastewater, pea-protein plastics and recombinant spider silk.
28. Sustainable food protein: cultured meat, microbial recombinant proteins, mycoprotein, insects, engineered plant protein.

---

## Numbers to say out loud
- RT is about 2.5 kJ per mole; k B T is about 4.1 times 10 to the minus 21 joules.
- Hydrogen bond: 20 to 25 kJ per mole.
- Folding entropy for 100 residues: about 250 kJ per mole.
- dsDNA persistence length 50 nanometres, ssDNA 2.2; the force ratio is about 23.
- Carbonic anhydrase: up to 600 000 reactions per second.
- Ribosome error rate: about 1 in 10 000.
- Chemical peptide synthesis: above 50 percent correct up to about 68 couplings.

## Formulas in words
- **Rate ratio:** k1 over k2 equals e to the minus (barrier 1 minus barrier 2) over RT.
- **Entropic spring:** force equals 3 k B T R over N l squared, with Kuhn length twice the persistence length and N the contour length over the Kuhn length.
- **Folding entropy:** T delta S equals N R T ln nu.
- **Library sizes:** single mutants 19 times n; double mutants n times n minus one over two, times 361.
- **Peptide mass:** sum of free amino acids minus 18 for each peptide bond. Charge at very acidic pH: one for the N-terminus plus one per lysine, arginine and histidine. Mass over charge: mass plus z protons, divided by z.
- **Antivenom:** grams of toxin, over average molar mass, gives moles; times antibodies per toxin; times 150 000 grams per mole; then round up to vials.

---

## Exam questions and answer key
- **Primary to quaternary structure?** Sequence; local helix or sheet; 3D fold; multiple chains.
- **Recognise amino acid classes?** Acidic, basic, aromatic, aliphatic, with examples.
- **Favourable and unfavourable contributions to folding; the folding problem?** Hydrophobic effect versus chain entropy; hydrogen bonds roughly neutral; Levinthal, the funnel, marginal stability.
- **Intrinsically disordered proteins?** No fixed structure; signalling; many partners; fold on binding.
- **Misfolding diseases?** Alzheimer's, Parkinson's, sickle cell (E6V fibrils).
- **Allostery?** Effector at a distant site changes activity; cooperativity; Bohr effect.
- **Voltage-gated ion channels?** Voltage-triggered, ion-specific, transistors; make the action potential.
- **Enzymes and their advantages?** Specificity, selectivity, regulation, mild conditions; lower the barrier.
- **Directed evolution?** Mutate, select, repeat; improves enzymes; stability caveat.
- **Antibodies?** Function, diversity generation, applications.
- **Nanobodies?** Small, stable, penetrating, producible.
- **Phage display?** Genotype–phenotype link; selection of binders.
- **Proteomics?** Mass-spectrometry identification against databases.
- **Chemical versus recombinant production; genetic code expansion?** Short and flexible versus complex and pure; amber codon reassignment.
- **Protein degradation and drugs?** Ubiquitin, proteasome, PROTACs.
- **Self-assembly examples?** Capsids, filaments, bilayers, ribosome, amyloid.
- **Sustainable food proteins?** Cultured meat, microbial, fungal, insect, plant.
- **Quantitative:** sequence-space sizes; energy landscapes and rate ratios; stoichiometry (antivenom, nitrogen fixation); polymer stretching forces; folding entropy versus size; peptide mass and charge; HP conversion.

## Teach-back challenges
1. Explain why stretching a polymer gets harder when it's warmer.
2. Explain why a single E-to-V mutation can cause a disease.
3. Explain how you'd get an antibody that binds at pH 4 when you only have one that binds at pH 7.
