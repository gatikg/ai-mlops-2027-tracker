# 2. How LLMs work

**The one-line version:** a language model repeatedly predicts the next token from all the tokens before it.

## Input

- **Token:** a chunk of text, often part of a word. In English, about ¾ of a word. Cost and limits are counted in tokens.
- **Tokenisation (BPE):** starts from bytes or characters and merges common pairs. It explains odd failures, such as counting letters.
- **Indic token cost:** Hindi and other Indian scripts often need more tokens for the same meaning, which raises cost and uses up context. Measure it with your provider's token counter.
- **Embedding:** a list of numbers representing meaning. Similar meanings sit close together.
- **Cosine similarity:** compares the direction of two embeddings. 1 means same direction. If vectors are normalised, it equals the dot product.
- **Context window:** the most tokens the model can consider at once, covering both input and output.

## Inside a transformer

- **Self-attention:** each token looks at the others and decides what matters. Each token makes a **query** (what am I looking for), a **key** (what do I offer) and a **value** (what I pass on).
  `Attention(Q,K,V) = softmax(QKᵀ / √d) V`
  Dividing by √d stops the scores growing so large that softmax becomes nearly one-hot and gradients vanish.
- **Multi-head attention:** several attentions in parallel, each free to track a different relationship.
- **Causal mask:** hides future tokens so the model can't cheat.
- **Positional information (RoPE):** attention has no sense of order, so position is added by rotating queries and keys.
- **Feed-forward layer, residuals, normalisation:** per-token processing, and tricks that keep deep networks trainable.
- **Cost:** plain attention grows with the square of the sequence length during prefill.
- **Mixture of Experts (MoE):** many sub-networks, with only a few used per token. You get a large model at a smaller compute cost, but all the weights still have to live somewhere. The Colibrì project (a 744B model with 25 GB of RAM) works by streaming experts from disk, which is why it is slow.
- **Encoder, decoder, both:** BERT reads (embeddings, classification). GPT-style writes. T5 does both.
- **Bi-encoder and cross-encoder:** a bi-encoder embeds query and document separately, so it's fast and can be pre-computed. A cross-encoder reads both together, so it's slower and more accurate. Use the first to find 50, the second to rank them.

## Output

- **Logits → softmax → probabilities**, then pick a token.
- **Temperature:** below 1 sharpens, above 1 flattens. 0 means take the top token. Even at 0, outputs can vary slightly between runs on real servers.
- **Top-k:** keep the k most likely tokens. **Top-p:** keep the smallest set whose probabilities add up to p.
- Some newer reasoning models restrict or ignore these settings. Check the docs.
- **Hallucination:** fluent but false text. The model is trained to produce likely text, not verified text. Reduce it with retrieval, permission to say "I don't know", citations and checks.
- **Reasoning models:** trained to spend extra tokens working through a problem first. Better at maths, code and planning. Slower and costlier, and wasteful for simple extraction.

## How they are trained

1. **Pretraining:** predict the next token over huge text.
2. **SFT (supervised fine-tuning):** learn from good example answers.
3. **Preference tuning:** **RLHF** trains a reward model from human rankings and optimises towards it. **DPO** skips the reward model and learns directly from chosen and rejected pairs. **GRPO** is a reinforcement method often used where answers can be checked, as in maths.
4. **Distillation:** a small model learns from a large one's outputs. Check the licence and terms first.

## Limits worth remembering

- **Knowledge cutoff:** it doesn't know recent events unless you supply them.
- **Lost in the middle:** information buried mid-context is used less reliably. Put key material near the start or end.
- **Multimodal input:** images and audio become tokens too, and can be expensive.

## Go deeper

- Read "The Illustrated Transformer" by Jay Alammar
- Then build a tiny GPT by following Andrej Karpathy's "Let's build GPT"
- Reference: the paper "Attention Is All You Need"

**Check yourself:** explain to a friend, without notes, why output tokens usually cost more than input tokens. *(Input is processed in parallel. Output is one pass per token.)*
