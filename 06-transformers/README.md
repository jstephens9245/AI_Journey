# 06 - Transformers (Days 51-62)

This section builds a working understanding of transformer internals.

## Material links from roadmap

- Days 51-59: [Stanford CS336 - Language Modeling from Scratch](https://cs336.stanford.edu/)
- Days 60-62: [Hugging Face LLM Course](https://huggingface.co/learn/llm-course)

## Day-by-day breakdown

1. Day 51 - NLP Basics

- Learn: tokens, corpora, sequence modeling framing.
- Build: text preprocessing mini-pipeline.
- Done when: pipeline outputs clean training-ready text.

2. Day 52 - Tokenization

- Learn: subword vs word tokenization and tradeoffs.
- Build: tokenizer experiments with sample corpus.
- Done when: vocab size and tokenization examples are logged.

3. Day 53 - Embeddings

- Learn: token embeddings and representation spaces.
- Build: embedding lookup demo.
- Done when: embedding vectors are integrated into model input.

4. Day 54 - Attention

- Learn: query/key/value mechanism conceptually.
- Build: single-head attention calculations.
- Done when: attention weights sum correctly and make sense.

5. Day 55 - Self-Attention

- Learn: same-sequence attention behavior.
- Build: self-attention on toy sequence.
- Done when: output dimensions and weights are verified.

6. Day 56 - Causal Attention

- Learn: masking to prevent future token leakage.
- Build: causal mask implementation.
- Done when: masked positions are not attended in output.

7. Day 57 - Multi-Head Attention

- Learn: head parallelism and concatenation.
- Build: multi-head wrapper around attention blocks.
- Done when: head outputs merge and project correctly.

8. Day 58 - Transformer Block

- Learn: residual connections, layer norm, MLP block.
- Build: one complete transformer block.
- Done when: block passes shape and forward tests.

9. Day 59 - Transformer From Scratch

- Learn: compose blocks into small model.
- Build: minimal transformer architecture.
- Done when: model can perform forward pass on token batches.

10. Day 60 - Hugging Face Intro

- Learn: model/tokenizer loading and inference basics.
- Build: first inference script using pretrained model.
- Done when: prompt-to-output generation runs locally.

11. Day 61 - Hugging Face Transformers

- Learn: dataset and trainer workflows.
- Build: fine-tuning style dry run on a tiny dataset.
- Done when: training script executes one full epoch.

12. Day 62 - Project 5

- Learn: integration and project structure.
- Build: Transformer from Scratch project with documentation.
- Done when: architecture, training, and inference are reproducible.

## Milestone

- Project 5 complete with clear architecture notes
