---
aliases: [Machine learning, ML, AI, Deep learning, DL, AI vs ML vs DL, Supervised learning, Unsupervised learning, Reinforcement learning, Overfitting, Training set, Validation set, Test set, Train validation test split, Hyperparameters, Objective function, Linear regression, Random forest, Support vector machine, SVM]
tags: [week6, concept]
---
# Machine learning basics

> **In one line:** **AI ⊃ ML ⊃ DL**. Supervised = **labels**, unsupervised = **no labels**, reinforcement = **rewards**. Split data into **train / validation / test** to catch **overfitting**.

## AI, ML, DL
```
AI  (machines doing "intelligent" tasks)
 └─ ML  (learn patterns from data instead of explicit rules)
     └─ DL  (neural networks with ≥ 3 layers)
```
- **ML is a subset of AI; DL is a method within ML using neural networks with three or more layers.**

## Three types of learning
| Type | Data | Analogy | Bio example |
|---|---|---|---|
| **Supervised** | **labelled** (input + correct answer) | teacher gives questions *and* answers | predict structure/activity from sequence |
| **Unsupervised** | **no labels**; find structure/clusters | sorting photos without knowing what's in them | cluster cells by gene expression |
| **Reinforcement** | an **agent acts in an environment** and gets **rewards/penalties** | training a dog: reward when it sits | optimise a design strategy |
- **Supervised learning as optimisation:** **search parameter space to minimise an objective (loss) function defined by prediction error.**

## Train / validation / test split
| Set | Used for |
|---|---|
| **Training** | **fit the model parameters** |
| **Validation** | **tune hyperparameters** / choose the model |
| **Test** | **unbiased final evaluation on unseen data** (touch only once!) |

## Overfitting
- The model is **so closely tuned to the training data** that it learns **noise and spurious correlations** → **great on training data, poor on new data**.
- Analogy: a student who memorises old exam answers but can't solve new questions.
- Remedies: more data, simpler model, regularisation, early stopping, cross-validation.
- (Underfitting = too simple, misses the real pattern.)

## Traditional ML methods (bio examples from the lecture)
- **Linear regression:** predict gene expression from sequence features.
- **Random forests:** classify compounds as active vs inactive.
- **Support vector machines (SVM):** predict antibody binding sites on proteins.
- These need **hand-made features**; deep learning learns features itself → [[Deep learning architectures]].

## Related
[[Deep learning architectures]] · [[Big data in biology]] · [[W6 official exam questions]] · [[Adaptive laboratory evolution]] (genetic algorithms)

*Source: BIO M06 slides "Machine learning overview", "Training ML methods", polls; official example questions*
