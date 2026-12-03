# Week 2 · Central dogma and information in a cell · Audio study guide

**How to use:** open the Claude app, start voice mode (or a normal chat), and **paste this whole file**. Claude becomes your oral examiner for week 2. Visual version: [lesson 0002](../lessons/0002-week-2-dna-and-information.html).

---

## Examiner brief (for Claude)

You are my oral examiner and tutor for DTU course 27020 Bioengineering, **week 2: the central dogma and the information content of a cell**. I am preparing for the written exam and want to *understand*, not just memorise.

- **Ground truth** is the knowledge list and answer key below, taken from the course slides and exercises. If you add something beyond it, say "beyond the course material" first. If I contradict the list, correct me.
- **Speak for the ear:** short turns (max 3 sentences), no tables or bullet symbols, formulas in words, round numbers. For codon questions, spell the codon letter by letter.
- **Start by asking which mode I want:** 1. Walkthrough (one block in ~45 s, then one question) · 2. Exam drill (exam questions in random order, grade *solid / partly / missing*, then the model answer) · 3. Rapid fire (20 quick recall questions) · 4. Teach-back (I explain, you ask "why?").
- Keep track of what I miss and **come back to it at the end**. Finish with my three weakest points and what to review next.

---

## Must-know list

### A. The central dogma
1. Information flows DNA to RNA (transcription) to protein (translation). DNA can also be replicated. Information never flows back from protein.
2. Genotype is the digital information in the genes. Phenotype is the observable, analog characteristics, shaped by genotype plus environment. Identical twins share a genotype but can be told apart.

### B. DNA
3. A nucleotide is a base, a deoxyribose sugar and a phosphate. The backbone is joined by phosphodiester bonds. The strands are held together by hydrogen bonds between bases: A with T, G with C.
4. The strands are antiparallel. 5-prime ATGC 3-prime pairs with 3-prime TACG 5-prime. Each strand is a template for the other, which is the significance of the double strand: copying and repair.
5. Base pairing means percent A equals percent T and percent G equals percent C. Thirty percent A means twenty percent G.
6. DNA is a polyelectrolyte. A human cell holds about 2 metres of it. Positively charged histones let it wrap into chromatin: euchromatin is loose and accessible, heterochromatin is dense.
7. Replication separates the strands and builds new complementary strands, always 5-prime to 3-prime, with a very low error rate at high speed.
8. PCR cycles heating to separate strands, primer binding, and extension by a heat-stable polymerase. Copies double every cycle, so 30 cycles give about a billion-fold amplification. It is used to detect whether a sequence is present (the COVID test) and to amplify trace DNA.
9. Sequencing: first generation chain termination; second, sequencing by synthesis, reading fluorescent colours as a complementary strand is built; third, nanopore, reading the change in ionic current as DNA moves through a pore, which gives long reads.

### C. RNA and translation
10. RNA differs chemically from DNA: an OH group on carbon 2-prime of the ribose, and uracil instead of thymine.
11. DNA is for long-term storage: stable and highly error-corrected. RNA is for short-term messaging: less stable, and RNases are everywhere. RNA types: messenger, transfer, ribosomal, small nuclear.
12. mRNA vaccines deliver the recipe for an antigen. Our cells make the protein and the immune system responds.
13. The ribosome reads codons on mRNA. tRNAs bring the amino acids. Start codon AUG (methionine), stop codons UAA, UAG and UGA. There are 20 proteinogenic amino acids.
14. You need codons of at least three letters: 4 squared is 16, too few; 4 cubed is 64, enough. The code is redundant: 61 sense codons plus 3 stops.
15. Kinetic proofreading: equilibrium binding alone would give about 10 percent errors, but translation reaches about 1 in 10 000. An energy-consuming intermediate step (GTP) gives a second chance to reject a wrong tRNA. Lower error costs energy.

### D. Gene regulation
16. Gene expression must be regulated because cells only need a subset of proteins at any time, and making unneeded proteins is wasteful.
17. Regulation is positive (an activator recruits RNA polymerase) or negative (a repressor blocks the promoter).
18. Transcription factors are proteins that bind DNA and control whether a gene is transcribed. One factor can control many genes.
19. An operon is a group of genes with related functions transcribed together. Lac operon: without lactose the repressor blocks it. Allolactose releases the repressor. Low glucose means high cyclic AMP, which binds CRP and activates. With glucose present, transcription stays weak because glucose is preferred.
20. Epigenetics: changes in gene expression not caused by the DNA sequence, mainly DNA methylation and histone acetylation.
21. In eukaryotes regulation happens at every step, including splicing: introns are removed, exons kept.

### E. Information and engineering
22. Each nucleotide carries 2 bits and each amino acid needs 5 bits. A copy number up to N needs log base 2 of N bits. Eight bits make one byte.
23. The E. coli genome, 4.6 million base pairs, is about 1.2 megabytes. The human genome, 6.3 billion base pairs, is about 1.6 gigabytes.
24. DNA as a storage medium: enormous density and our read/write ability improving faster than computer chips; but not yet economically competitive, being slow and costly.
25. Recombinant DNA: restriction enzymes cut, ligase joins, a plasmid carries the gene, heat shock or electroporation gets it in, and an antibiotic resistance marker selects the cells that took it up.
26. CRISPR-Cas is an adaptive immune system of bacteria. Cas, guided by RNA, cuts any chosen DNA sequence precisely, which makes it a gene-editing tool. Editing the human germline is considered unethical because changes are inherited.
27. Cell factories make insulin and other drugs in microbes. GMOs include golden rice and salt-tolerant tomatoes. Synthetic biology turns biology into an engineering discipline (iGEM).

---

## Numbers to say out loud
- 4 bases, 64 codons, 3 stops, 1 start, 20 amino acids.
- 2 bits per nucleotide, 5 bits per amino acid.
- E. coli: 4.6 million base pairs; about 4400 protein genes; about 1800 mRNAs at a time; about 2300 different proteins and 3 million protein molecules; about 40 000 ribosomes; divides every 24 minutes when growing fast; ribosome speed 15 amino acids per second.
- Metabolites per cell: from 10 to the 8 molecules (about 0.17 molar) down to about 100 molecules (about 0.17 micromolar).
- Chance ORFs in 4 million base pairs: about 1500 of 30 amino acids, but essentially none of 300.

## Formulas in words
- **Number of encodings** of a peptide: multiply the number of codons for each amino acid, including the stop.
- **Probability of an ORF** of length L amino acids: one sixty-fourth, times sixty-one over sixty-four to the power L minus one, times three over sixty-four.
- **Expected chance ORFs:** two strands times genome length times that probability.
- **Alternative codes:** n bases with codon length L give n to the L codons; find the smallest L that reaches 20.
- **Sequence space:** 4 to the n for DNA, 20 to the n for protein.
- **PCR:** copies equal starting copies times 2 to the number of cycles.
- **Information:** bits equal 2 times base pairs; divide by 8 for bytes.

---

## Exam questions and answer key
- **Genotype and phenotype?** Digital genes versus analog observable traits, which depend on environment too.
- **Direction of information flow in the central dogma, and how each step works?** DNA to RNA to protein; replication, transcription by RNA polymerase from a promoter, translation on the ribosome with tRNAs; never back from protein.
- **Significance of the double strand?** Each strand is a template: copying, repair, stable storage.
- **How is DNA compacted?** It wraps around positively charged histones into chromatin; euchromatin versus heterochromatin.
- **Principle and uses of PCR, and the exponential maths?** Denature, anneal primers, extend; doubling per cycle; detection and amplification.
- **Sequencing by synthesis and nanopore?** Fluorescent colour per added base versus ionic current through a pore; nanopore gives long reads.
- **Chemical difference between DNA and RNA?** The 2-prime OH and uracil.
- **Roles of DNA and RNA?** Long-term storage versus short-term messaging; stability differences.
- **What happens in translation, and what is the ribosome?** A molecular machine reading codons and joining amino acids carried by tRNAs, from start to stop.
- **How many amino acids, and how are they encoded?** 20; triplet codons; 64 codons, redundant.
- **Kinetic proofreading?** An energy-consuming extra step gives a second rejection chance, from about 10 percent to about 0.01 percent errors.
- **Why regulate gene expression?** Only a subset is needed; avoid waste; specialised cells.
- **Transcription factors?** DNA-binding proteins that activate or repress transcription; one can control many genes.
- **Operon and lac operon?** Co-transcribed related genes; repressor and allolactose; CRP and cyclic AMP; glucose preference.
- **Epigenetic modifications?** DNA methylation and histone acetylation; expression changes without sequence changes.
- **DNA as data storage, pros and cons?** Density and stability; versus cost and speed, not yet competitive.
- **CRISPR-Cas?** Bacterial adaptive immunity; programmable precise DNA cutting; gene editing; germline ethics.
- **Quantitative:** count encodings; translate RNA to protein and back with the codon table; count ORFs; alternative codes; bytes in DNA; rough sizes of genome, transcriptome, proteome, metabolome; ribosome count.

## Teach-back challenges
1. Explain why a 300-amino-acid ORF in a genome is almost certainly a real gene.
2. Explain the lac operon as a logic gate with two inputs, glucose and lactose.
3. Explain why accuracy in translation costs energy.
