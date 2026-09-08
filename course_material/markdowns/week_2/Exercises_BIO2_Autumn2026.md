# **BIO2 – Central dogma and information content in a cell** 

27020 Bioengineering · Exercises · Autumn 2026 

**How to work with these exercises** 

- These are order-of-magnitude estimates. One or two significant figures is all that is expected. 

- Every part marked with an arrow has a matching question in the DTU Learn quiz. Work out the number here, then enter it there. 

- Parts without an arrow are discussion questions. There is no single number to find — discuss them in your group. 

- The RNA codon table you need for Questions 1 and 2 is in the appendix at the end. 

#### **Things you will need repeatedly** 

- There are 4 bases and 64 codons. 3 codons are stop codons; ATG (AUG in RNA) is the start codon. 

- There are 20 proteinogenic amino acids. 

- Avogadro's number NA = 6.02 · 10²³ mol⁻¹. 

- 1 byte = 8 bits. A symbol with N possible values needs log₂N bits: a nucleotide needs 2 bits, an amino acid needs 5 bits (because 2⁵ = 32 ≥ 20). 

## **Question 1 – Encoding a peptide** 

You want to engineer an E. coli strain to produce a peptide with the amino acid sequence 

#### **`M V R V A I N G F G *      (* = stop)`** 

Use the RNA codon table in the appendix. Careful: the table is written in RNA bases (A, U, G, C), while you are asked for DNA (A, T, G, C). 



<!-- Start of picture text -->
G Glycine Gly P Proline Pro<br>A Alanine Ala V Valine Val<br>L Leucine Leu I Isoleucine le<br>M Methionine Met C Cysteine Cys<br>F Phenylalanine Phe Y Tyrosine Tyr<br>W Tryptophan ‘Trp H Histidine His<br>K Lysine Lys R Arginine Arg<br>Q Glutamine Gln N Asparagine Asn<br>E Glutamic Acid Glu D Aspartic Acid Asp<br>S Serine Ser T Threonine Thr<br><!-- End of picture text -->

_The one-letter and three-letter codes for the amino acids in this peptide._ 

### **1a) Write a DNA sequence** 

Give one DNA sequence that encodes this peptide. (Any valid sequence will do; there are many.) 

### **1b) How many are there?** 

How many different DNA sequences could encode this same peptide? 

Hint: go through the peptide one position at a time and count how many codons the table offers for that amino acid. Then combine those numbers. Do not forget the stop codon. 

_→ Quiz question BIO2-01_ 

## **Question 2 – Open reading frames** 

An open reading frame (ORF) is a stretch of DNA that starts with a start codon and runs, in the same reading frame, until a stop codon. Some ORFs are real protein-coding genes; others occur simply by chance. In this question you estimate how often chance alone would produce one. (Ignore introns throughout.) 



<!-- Start of picture text -->
1. [MJ CAA TGG GGA AAT GTT ACC AGG TCC GAA CTT ATT GAG GTA AGA CAG ATT<br>2. A TGC AAT GGG GAA MINE TTA CCA GGT CCG AAC TTA TTG AGG MMMM GAC AGA TTT AA<br>3. AT GCA MIG GG AAA TGT TAC CAG GTC CGA ACT TAT JM] GGT AAG ACA GAT TTA A<br><!-- End of picture text -->

_The three reading frames of a DNA strand._ 

### **2a) The chance of a short ORF** 

Consider a random DNA sequence, read in one reading frame. We want the probability that it contains an ORF of 90 nucleotides, i.e. 30 amino acids. 

**Build the probability from three factors:** 

- The first codon must be the start codon ATG. Of the 64 codons only one is ATG, so this has probability 1/64. 

- The next 29 codons must not be stop codons. There are 3 stop codons, so a codon is a stop codon with probability 3/64, and is not one with probability 1 − 3/64. 

- The codon that follows must be a stop codon: probability 3/64. 

**Task: Put these together and calculate the probability.** 

_Note on counting: here the stop codon is not counted as part of the 90 nucleotides, so the 90 nucleotides give 30 amino acids (the starting methionine plus 29 more)._ 

_→ Quiz question BIO2-02_ 

### **2b) The chance of a normal-length ORF** 

Most proteins are much longer than 30 amino acids. Repeat the calculation for a protein of typical length, 300 amino acids. 

_→ Quiz question BIO2-03_ 

### **2c) How many would you expect in a genome?** 

A typical bacterial genome is about 4 million base pairs. How many ORFs by pure chance would you expect in a random sequence of that size — for short proteins (30 amino acids) and for typical proteins (300 amino acids)? 

Assume that an ORF could start at any position, and remember that DNA has two strands and that genes can be encoded in either direction, which gives a factor of 2. Ignore edge effects. 

- _→ Quiz question BIO2-04 and BIO2-05_ 

### **2d) Find the ORF** 

The sequence below contains one or more ORFs. If the longest one were translated, how many amino acids long would the resulting protein be? 

```
TTGTATGAGTGTGTCTACCGCCAAGAGGTCGCTGGATGTC
GTTTCTCCGGGTTCATTAGCGGAGTTTGAGGGTTCAAAAT
CTCGTCACGATGAAAAGAAGTAGGCTACTTTA
```

Hint: find each ATG, then read forward in steps of three from there until you hit TAA, TAG or TGA. Count the amino acids, not the nucleotides, and remember the stop codon is not translated. 

_→ Quiz question BIO2-06_ 

## **Question 3 – The size of sequence space** 

### **3a) A genetic code with only two bases** 

Imagine an alternative genetic code that uses only 2 distinct bases instead of 4, and still has to encode the 20 amino acids. How many bases long would a codon have to be? 

_→ Quiz question BIO2-07_ 

### **3b) Counting sequences** 

How many distinct amino acid sequences of length 4 are there? 

- _→ Quiz question BIO2-08_ 

### **3c) Put them in order** 

Order the following four quantities from smallest to largest: 

- the number of distinct amino acid sequences of length 2 

- the number of distinct DNA sequences of length 3 

- the number of distinct amino acid sequences of length 4 

- the number of distinct DNA sequences of length 5 

- _→ Quiz question BIO2-09_ 

## **Question 4 – The information content of a cell** 

How much information would you need in order to describe a living cell? Part of it sits in the DNA — but how much sits in everything else? In this question you estimate both, for E. coli, and compare them. 

All the calculations are rough. The point is to get the orders of magnitude right, and along the way to pick up some useful numbers about how genome, transcriptome, proteome and metabolome relate to each other. 

#### **How to count information:** 

- A nucleotide has 4 possible values, so it needs 2 bits. An amino acid has 20 possible values, so it needs 5 bits (2⁵ = 32 ≥ 20). 

- To describe a molecule that is present in several copies you also need to encode the copy number. A copy number of up to N needs log₂N bits, rounded up. 

• 8 bits = 1 byte. 

### **4a) The E. coli genome** 

The E. coli genome is 4.6 million base pairs. 

- How many bytes of information does it hold? 

- Assume the DNA fills the whole cell, with a volume of 1 µm³. What is the data density, in gigabytes per cubic metre? 

_→ Quiz question BIO2-10 and BIO2-11_ 

Discuss: look up the capacity and physical size of a modern SSD and compare its data density with the value you just calculated. Keep in mind that almost all of the SSD is dedicated to storing data, whereas DNA is only about 0.5% of the weight of an E. coli cell. 

### **4b) A human cell** 

A human cell contains 6.3 billion base pairs. 

- How many gigabytes is that? 

- If that DNA were spread through the whole cell (a sphere of 50 µm diameter), what would the data density be? And by what factor does the density increase if the DNA is instead packed into the nucleus (a sphere of 10 µm diameter)? 

_→ Quiz question BIO2-12 and BIO2-13_ 

### **4c) The transcriptome** 

Now back to E. coli, and to all the RNA molecules present at one moment. In a landmark study (Taniguchi et al., Science 2010) about 1800 mRNA transcripts were found in a single cell at any one time. The highest copy number of any single transcript was about 3, and the average length of a transcript is 1000 nucleotides. 

How many bytes are needed to describe the transcriptome? 

Hint: for each transcript you need 2 bits per nucleotide for the sequence, plus a couple of bits for the copy number. Because the copy numbers are so low, you can assume that essentially all 1800 transcripts are different from one another. 

- _→ Quiz question BIO2-14_ 

### **4d) The proteome** 

E. coli has about 4400 protein-coding genes, but at any one time during growth about 2300 different proteins are expressed (Soufi et al., Frontiers in Microbiology 2015). The highest copy number of a single protein is about 300 000, the total number of protein molecules is about 3 million per cell, and the average protein is 300 amino acids long. 

- How many bytes are needed to describe the proteome? (You need 5 bits per amino acid, plus enough bits to encode a copy number of up to 300 000.) 

- A fast-growing E. coli divides in about 24 minutes, and a ribosome adds about 15 amino acids per second. How many ribosomes does the cell need? 

- _→ Quiz question BIO2-15 and BIO2-16_ 

Discuss: that is far more ribosomes than the roughly 1800 mRNA transcripts present at any one time. How is that possible? 

### **4e) The metabolome** 

A cell also contains small molecules — sugars, ions, nucleotides, ATP and so on. The abundances of the 100 most common small species in E. coli have been measured (Bennett et al., Nature Chemical Biology 2009). They range from more than 10⁸ molecules per cell down to about 100 per cell. 

- What concentrations do these two extremes correspond to? (The cell volume is 1 µm³ = 10⁻¹⁵ L.) 

- How many bytes are needed to describe the metabolome? Assume you only need to identify which of the top 100 species it is, plus its copy number. 

- _→ Quiz question BIO2-17 and BIO2-18_ 

### **4f) Adding it up** 

Discuss: is more information encoded in the E. coli DNA, or in the rest of the cell? What else would you have to include to capture the full information content of a cell? 

### **4g) And in a human cell?** 

Discuss: how would this estimate change for a eukaryotic cell, for example a human one? 

## **Appendix: RNA codon table** 



<!-- Start of picture text -->
GENETIC CODE TABLE<br>SECOND LETTER<br>uuu ucu AU ugu<br>wc}UUAuus ten UCAucGvec pa uacl™|UAAUAG_Stop)Stop} uscUGG— foTrp<br>Gilg CuUcuc|., ccucoc|, CAUcacht® CGUGac n FI<br>CUAcus CCAcca CAA)CAG  cn caacoca (“9 [AS3<br>5|.) i av),le acu eedAsn redid Ser 5<br>ZA AUC ACC AAC AGC<br>ava aca [7 AAA AGA } gy 3<br>uc wer) acc} aactvs ace |*'9<br>GUU GCU rat GGU<br>cuc|y,, Goc|,,, Gact? Gac |<br>GU AG acaGCG [48 GA AG cy GG AG<br><!-- End of picture text -->

