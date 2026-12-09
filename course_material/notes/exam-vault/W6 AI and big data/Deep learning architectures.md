---
aliases: [Neural network, Neural networks, Convolutional neural network, CNN, Convolutional layers, Attention, Attention mechanism, Transformer, Transformers, Transfer learning, Fine-tuning, Denoising diffusion, Diffusion model, Generative AI, Protein language model]
tags: [week6, concept]
---
# Deep learning architectures (NNs, CNNs, transformers, transfer learning, diffusion)

> **In one line:** neural networks **learn nonlinear patterns without hand-made features**. **CNNs** find local sequence motifs, **attention/transformers** link **distant positions**, **transfer learning** reuses pre-trained models, and **diffusion** generates new data by **reversing added noise**.

## Neural networks
- **"A series of algorithms that try to recognise underlying relationships in data through a process that mimics the way the human brain operates."** Layers of connected "neurons" (weighted sums + nonlinear activation).
- ✅ Useful for biology: they **approximate complex nonlinear functions without explicit feature engineering**.
- ❌ They do **not** guarantee generalisation, do **not** remove the need for experiments, and do **not** automatically include physics.
- For structure prediction they **recognise patterns in sequence data**.

## Convolutional layers (CNNs)
- Slide small filters along the input → detect **local patterns/motifs** wherever they occur.
- **Many deep-learning protein models use convolutional layers for sequence pattern recognition** (official answer).

## Attention & transformers
- **Attention** lets the model **focus on specific parts of the input**, **dynamically weighing how important** each position is for every other position.
- **Transformers** (built on attention) suit proteins because they **learn contextual relationships between distant sequence positions**; residues far apart in the sequence can touch in the fold.
- Basis of protein language models and AlphaFold's architecture.

## Transfer learning
- Take a model **pre-trained** on a big dataset → **fine-tune** on a new (small) task.
- Advantage: **faster and often more accurate training**, especially when labelled data is scarce.

## Denoising diffusion (generative models)
- Training: **add noise to data in increasing amounts**, then learn to **reverse the process**.
- Generation: start from **pure noise** → denoise step by step → **new realistic data** (images such as "person walking through New York"; or **new protein structures** → RFdiffusion).

## Related
[[Machine learning basics]] · [[AlphaFold and structure prediction]] · [[W6 official exam questions]]

*Source: BIO M06 slides "Pay attention to transformers", "RFdiffusion"; official example questions*
