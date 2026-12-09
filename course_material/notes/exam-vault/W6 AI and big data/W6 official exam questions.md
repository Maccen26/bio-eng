---
aliases: [W6 exam questions, AI exam questions, M06 example questions, AI quiz answers]
tags: [week6, exam-questions]
---
# W6: the 16 official example questions (with answers) ⭐

> These come from the teacher's file `All Exam questions with answers.pdf`. The exam is "not word for word", so learn **why** each answer is right.

| # | Question (short) | ✅ Answer | Why the others are wrong / note |
|---|---|---|---|
| 1 | AlphaFold's breakthrough area? | **Protein folding (structure) prediction** | not DNA sequencing, metabolic pathways, ribosome structure |
| 2 | Proteomics data type needing AI/big data? | **Mass-spectrometry data** | single structures, peptides, charges are small/simple |
| 3 | How do neural networks help predict structures? | **They recognise patterns in sequence data** | they don't measure pH or compute thermodynamics |
| 4 | Why is big data crucial for protein–protein interactions? | **Complex and large number of potential interactions** | proteins have many interactions; data is plentiful |
| 5 | Database for protein structures for AI? | **Protein Data Bank (PDB)** | GenBank = DNA, NCBI Taxonomy = organisms, BLAST = search tool |
| 6 | Main folding challenge AI tackles? | **Predicting the 3D arrangement of amino acids from the sequence** | the sequence is already known |
| 7 | Feature DL models use for sequence pattern recognition? | **Convolutional layers** | random forests/SVM/linear regression are not deep learning |
| 8 | AI vs ML vs DL? | **ML ⊂ AI; DL ⊂ ML = neural networks with ≥ 3 layers** | not the same thing; DL isn't the overarching field |
| 9 | Main advantage of transfer learning? | **Faster and often more accurate training** | needs *less* data; not trained from scratch |
| 10 | Pitfall of databases biased to well-studied proteins? | **Model may not recognise less common proteins** | |
| 11 | Supervised vs unsupervised vs reinforcement? | **Labelled data / no labels / agent with rewards & penalties** | |
| 12 | Neural networks in ML? | **Algorithms that recognise relationships in data, mimicking the brain** | not databases, not consciousness, not only neuroscience |
| 13 | Overfitting? | **So tuned to training data (noise) that it performs poorly on new data** | (A = underfitting) |
| 14 | Why train/validation/test? | **Training, hyperparameter tuning, unbiased evaluation on unseen data** | |
| 15 | Attention in transformers? | **Focus on specific parts of the input, dynamically weighing importance** | not even spreading; not visual only |
| 16 | Denoising diffusion? | **Add noise in increasing amounts, then reverse to reconstruct clean data** | not audio filtering; not noise-free training |

## Bonus: lecture poll answers
- Biology is big data because → **heterogeneous multi-scale data must be integrated**
- Combine omics + imaging → **complementary processes at different scales**
- Biology harder to model → **stochastic interactions across coupled scales**
- Good on training, bad on test → **learned noise & spurious correlations**
- Deep nets for sequences → **approximate nonlinear functions without feature engineering**
- Supervised learning (optimisation) → **minimise an objective function of prediction error in parameter space**
- Structure prediction was hard → **non-local interactions, vast conformational space**
- AlphaFold's success suggests → **statistical learning captures implicit physics**
- 3D structure enables → **rational design against binding interfaces**
- Transformers suit proteins → **contextual relationships between distant positions**

## Related
[[Machine learning basics]] · [[Deep learning architectures]] · [[AlphaFold and structure prediction]] · [[Proteomics and databases]] · [[Big data in biology]]
