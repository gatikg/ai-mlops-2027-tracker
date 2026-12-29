# 6. Serving, inference and fine-tuning

For most jobs you need the ideas and the arithmetic, not the implementation.

## The 20 words

**Level 1**
1. **Tokens:** the units of text a model reads and writes.
2. **Model weights:** the learned numbers. Memory ≈ parameters × bytes each, so 7 billion at 16-bit ≈ 14 GB.
3. **Latency:** how long one request takes.
4. **Throughput:** how much work the system finishes per second.
5. **Context window:** the most tokens considered at once.

**Level 2**

6. **Batching:** process several requests together to use the GPU fully.
7. **KV cache:** stores the keys and values of earlier tokens, so each new token doesn't recompute them. It trades memory for speed.
8. **Quantisation:** store weights in fewer bits (8 or 4). Smaller and often faster, with some quality loss. Test on your task.
9. **TTFT:** time to first token. Mostly queueing plus reading the prompt.
10. **Inter-token latency:** the gap between tokens while streaming.

**Level 3**

11. **Continuous batching:** requests join and leave the batch at every step, instead of waiting for the slowest.
12. **Prefill and decode:** prefill reads the prompt in parallel and is limited by compute. Decode writes one token at a time and is limited by memory bandwidth.
13. **Prefix caching:** reuse the KV cache of a shared beginning.
14. **Paged attention:** keep the KV cache in small blocks, like memory pages in an operating system, so less is wasted. The idea behind vLLM.
15. **Tensor parallelism:** split each layer across GPUs when a model doesn't fit on one.

**Level 4**

16. **Speculative decoding:** a small model guesses several tokens and the large one checks them together. Faster, and with the standard method the output distribution is unchanged.
17. **Disaggregated serving:** run prefill and decode on separate machines so they don't disturb each other.
18. **KV-aware routing:** send a request to the server that already holds its prefix.
19. **Expert parallelism:** spread an MoE model's experts across GPUs.
20. **Goodput:** requests per second that *meet your latency target*. More honest than raw throughput.

## Arithmetic for interviews

- **KV cache size** ≈ 2 × layers × KV heads × head size × tokens × bytes. It grows with context length and number of users.
- **GPU cost per million tokens** = hourly price ÷ (tokens per second × 3,600) × 1,000,000. At $2 an hour and 1,000 tokens a second, about **$0.56** at full use. At 10% use, about $5.60.
- **Averages lie.** Report p50, p95 and p99.

## API or self-hosted?

| Choose an API when | Choose self-hosting when |
|---|---|
| Traffic is low or uneven | Traffic is high and steady |
| You need top quality | A small model is good enough |
| You have no GPU team | Data can't leave, or you need full control |

**Tools:** **vLLM** and SGLang for servers, **Ollama** and llama.cpp (**GGUF** files) for laptops. **Cold starts** happen while large weights load, so keep a warm copy. Autoscale on queue length, not CPU.

## Fine-tuning

**Try first:** better prompt → examples → RAG → a different model. Fine-tune when you need consistent style or format, a narrow skill, or a smaller and cheaper model, **and** you have good examples and an eval.

- **Full fine-tuning:** update all weights. Costly.
- **LoRA:** freeze the model and train small add-on matrices.
- **QLoRA:** LoRA on a 4-bit model. Fits on one consumer GPU for small models.
- **PEFT** and **TRL:** Hugging Face libraries for adapters and for SFT, DPO and GRPO.
- **DPO** needs chosen and rejected pairs. **GRPO** needs a reward you can compute.
- **Catastrophic forgetting:** gaining your skill while losing others. Test general ability too.
- **Always compare** with the untuned model *and* a well-prompted one on held-out data.
- A few hundred clean, varied examples beat thousands of messy ones.

**Build:** project 6.
