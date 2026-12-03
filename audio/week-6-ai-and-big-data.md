# Week 6 · AI and big data in biology · Audio study guide

**How to use:** open the Claude app, start voice mode (or a normal chat), and **paste this whole file**. Claude becomes your oral examiner for week 6. The exam questions for this week are multiple choice, so Claude can read them to you as A/B/C/D. Visual version: [lesson 0006](../lessons/0006-week-6-ai-and-big-data.html).

---

## Examiner brief (for Claude)

You are my oral examiner and tutor for DTU course 27020 Bioengineering, **week 6 (module M06): AI and big data in biology**. I am preparing for the written exam and want to *understand*, not just memorise.

- **Ground truth** is the knowledge list and answer key below, taken from the course slides and the official example questions. If you add something beyond it, say "beyond the course material" first. If I contradict the list, correct me.
- **Speak for the ear:** short turns (max 3 sentences), no tables or bullet symbols.
- **Start by asking which mode I want:** 1. Walkthrough (one block in ~45 s, then one question) · 2. MCQ drill (read the official questions with four options, shuffling the options and not always putting the right one in the same place; after my answer, explain why the others are wrong) · 3. Rapid fire (definitions) · 4. Teach-back (I explain a concept, e.g. overfitting or attention, to a first-year; you ask "why?").
- Keep track of what I miss and **come back to it at the end**. Finish with my three weakest points and what to review next.

---

## Must-know list

### A. Big data in biology
1. "AI is transforming biology from a discovery into an engineering discipline." Biology is an extreme-scale data problem: cells are self-replicating factories, proteins are nanomachines, DNA is a 3-billion-letter codebase.
2. Biology is a big-data science not only because of size, but because understanding requires integrating heterogeneous, multi-scale data types with different statistical properties.
3. The omics: genomics, transcriptomics, proteomics, metabolomics, plus imaging. The first human genome took 13 years; now thousands can be analysed overnight.
4. In proteomics, mass-spectrometry data needs AI and big-data methods.
5. Combining genomics, proteomics and imaging improves disease models because different modalities capture complementary processes at different scales.
6. Protein–protein interaction studies need big data because the number of potential interactions is huge and complex.
7. Biological systems are harder to model than engineered ones because of stochastic interactions across many coupled spatial and temporal scales.
8. Why biology is hard for AI: noisy data, few labels, expensive experiments, high dimensionality, physics constraints.
9. Bias: databases favour well-studied proteins, so models may fail on less common proteins.
10. Databases: the Protein Data Bank holds experimental 3D structures. The AlphaFold database and UniProt hold about 200 million predicted structures. GenBank holds sequences, NCBI Taxonomy classifies organisms, and BLAST is a search tool.

### B. Machine learning basics
11. AI contains machine learning, which contains deep learning. Deep learning means neural networks with three or more layers.
12. Supervised learning uses labelled data, like a teacher giving questions and answers. Unsupervised learning finds structure without labels, like sorting photos without knowing what's in them. Reinforcement learning has an agent learning from rewards and penalties, like training a dog.
13. From an optimisation view, supervised learning searches parameter space to minimise an objective function defined by prediction error.
14. The training set fits parameters, the validation set tunes hyperparameters, and the test set gives an unbiased estimate on unseen data.
15. Overfitting: the model fits the training data so closely that it learns noise and spurious correlations, so it does well on training data and poorly on new data.
16. Traditional methods: linear regression (gene expression from sequence), random forests (active versus inactive compounds), support vector machines (antibody binding sites on proteins).

### C. Deep learning tools
17. Neural networks are algorithms that recognise relationships in data through layers, loosely inspired by the brain. They suit biology because they approximate complex nonlinear functions without hand-made features. They do not guarantee generalisation and do not replace experiments.
18. Many protein models use convolutional layers for sequence pattern recognition.
19. Attention lets a model focus on specific parts of the input, weighing each position's importance for the others. Transformers suit proteins because they learn relationships between distant sequence positions.
20. Transfer learning fine-tunes a pre-trained model on a new task, which gives faster and often more accurate training when data is scarce.
21. Denoising diffusion adds noise to data in increasing amounts, learns to reverse it, and generates new data from noise.

### D. Applications
22. The structure-prediction problem: predict the 3D arrangement of amino acids from the sequence. It was historically hard because of complex non-local interactions in a vast conformational space.
23. DeepMind's AlphaFold was the breakthrough in protein structure prediction. Its success suggests statistical learning from large structural datasets can capture implicit physical constraints.
24. Knowing a protein's 3D structure most directly enables rational design of molecules that target specific binding interfaces.
25. RFdiffusion combines structure prediction with diffusion to design new proteins from scratch (David Baker's de novo design).
26. DTU examples: de novo binders that neutralise snake-venom toxins and rescued mice; binders that guide T cells to kill cancer cells presenting intracellular antigens; also migraine, detergents and cheese.
27. AlphaGenome: only about 2 percent of the genome codes for proteins. AlphaGenome predicts gene expression from DNA, interprets disease mutations and finds regulatory elements.
28. Ethics: AI-designed pathogens, data privacy, bias in medical AI, accessibility. The next ten years: AI-designed drugs, personalised medicine, digital cell twins, autonomous labs.

---

## Official example questions and answers (Claude: shuffle the options when you read them)
1. AlphaFold's breakthrough area? **Protein folding prediction.** (Not DNA sequencing, metabolic pathways or ribosome structure.)
2. Which proteomics data type needs AI and big data? **Mass-spectrometry data.**
3. How do neural networks help predict protein structures? **They recognise patterns in sequence data.**
4. Why is big data crucial for protein–protein interactions? **The complex and large number of potential interactions.**
5. Which database is commonly used for protein structures for AI? **The Protein Data Bank.** (Not GenBank, NCBI Taxonomy or BLAST.)
6. The main folding challenge AI tackles? **Predicting the 3D arrangement of amino acids from the sequence.**
7. Which feature do deep-learning models in protein science use for sequence patterns? **Convolutional layers.**
8. The relationship between AI, ML and DL? **ML is a subset of AI; DL is a method within ML using neural networks with three or more layers.**
9. Main advantage of transfer learning? **Faster and often more accurate training.**
10. Pitfall of databases biased towards well-studied proteins? **The model may not recognise less common proteins.**
11. Supervised versus unsupervised versus reinforcement? **Labelled data; no labels; an agent with rewards and penalties.**
12. Neural networks in ML? **Algorithms that recognise relationships in data in a way that mimics the brain.**
13. Overfitting? **So tuned to the training data that it fails on new data, having captured noise.**
14. Why train, validation and test? **Training, hyperparameter tuning, and unbiased evaluation, respectively.**
15. Attention in transformers? **Focuses on specific parts of the input, dynamically weighing their importance.**
16. Denoising diffusion? **Adds noise in increasing amounts, then reverses the process to reconstruct the data without noise.**

## Lecture poll questions (also good drill material)
- Biology is big data mainly because? Heterogeneous, multi-scale data must be integrated.
- Why combine genomics, proteomics and imaging? Complementary processes at different scales.
- Why is biology harder to model than engineered systems? Stochastic interactions across coupled scales.
- Good on training data, bad on new data? It learned noise and spurious correlations.
- Why deep networks for sequences and structures? They approximate nonlinear functions without feature engineering.
- Structure prediction was historically hard because? Non-local interactions and a vast search space.
- AlphaFold's success suggests? Statistical learning can capture implicit physics.
- Knowing 3D structure most directly enables? Rational design against binding interfaces.
- Transformers suit protein sequences because? They learn relationships between distant positions.

## Teach-back challenges
1. Explain overfitting using a student who memorises old exam answers.
2. Explain why attention helps for proteins, where residues far apart in sequence touch in the fold.
3. Explain how a diffusion model can "imagine" a new protein.
