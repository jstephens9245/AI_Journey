# 08 - Tiny GPT (Days 73-80)

This section is a hands-on GPT build from first principles.

## Material links from roadmap

- Days 73-80: [Stanford CS336 - Language Modeling from Scratch](https://cs336.stanford.edu/)
- Supporting material: [Hugging Face LLM Course](https://huggingface.co/learn/llm-course)

## Day-by-day breakdown

1. Day 73 - GPT Architecture

- Learn: decoder-only transformer structure.
- Build: architecture sketch and module plan.
- Done when: module boundaries are defined before coding.

2. Day 74 - Dataset

- Learn: corpus selection, cleaning, and train/val split.
- Build: tiny GPT training dataset pipeline.
- Done when: dataset is tokenized and cached.

3. Day 75 - Token and Positional Embeddings

- Learn: embedding composition for sequence input.
- Build: embedding layer implementation.
- Done when: embedding outputs have expected dimensions.

4. Day 76 - Attention

- Learn: causal attention internals in GPT context.
- Build: masked attention module.
- Done when: future-token masking is verified in tests.

5. Day 77 - Transformer Block

- Learn: block composition and residual flow.
- Build: stackable transformer block.
- Done when: block stack forward pass works end to end.

6. Day 78 - Training Loop

- Learn: batching, optimization, checkpointing.
- Build: full training loop with periodic validation.
- Done when: checkpoints save and loss trends downward.

7. Day 79 - Text Generation

- Learn: sampling controls and output quality checks.
- Build: generation script for prompts.
- Done when: generated text is coherent for short prompts.

8. Day 80 - Project 7

- Learn: packaging and final validation.
- Build: complete Tiny GPT project with run instructions.
- Done when: train and generate commands are reproducible.

## Milestone

- Project 7 complete with from-scratch GPT implementation
