# Interview: LLMs and RAG

Say your answer aloud before reading. Good answers have a shape: **direct answer → why → trade-off → how you'd measure it.**

## LLM basics

**1. What happens between typing a prompt and seeing the first word?**
Text becomes tokens, then embeddings. The model processes the whole prompt in parallel (prefill), filling the KV cache, and produces probabilities for the next token. One is picked and streamed. Time to first token is mostly queueing plus prefill.

**2. Explain attention without a formula.**
Each token asks a question (query), and every token advertises what it holds (key). Good matches contribute their content (value). So "it" can pull meaning from the noun it refers to.

**3. Why divide by √d?**
Dot products grow with dimension. Large values make softmax nearly one-hot, so gradients vanish. Scaling keeps the variance steady.

**4. What does a KV cache do, and what does it cost?**
It stores earlier keys and values, so each new token needs only its own. It costs memory that grows with context length and with the number of users at once.

**5. Temperature, top-p, top-k?**
Temperature reshapes the distribution. Top-k keeps a fixed number of tokens. Top-p keeps the smallest set reaching probability p. For extraction, stay low.

**6. Is temperature 0 deterministic?**
Not reliably. Batching, floating-point order and server changes can alter results. Design tests to tolerate variation.

**7. Why do models hallucinate, and what do you do?**
They're trained to produce likely text, and often rewarded for answering over admitting doubt. Ground answers in sources, allow "I don't know", require citations, verify claims, and measure the rate.

**8. Prompting, RAG or fine-tuning?**
Prompt first. RAG when knowledge is missing, private or changing. Fine-tune for steady behaviour, format, or a cheaper small model. They combine.

**9. A million-token context exists. Is RAG dead?**
No. Sending everything costs more and is slower, attention gets less reliable, and you still need permissions, freshness and citations. For a small, stable set of documents, though, long context with caching is simpler, and I'd choose it.

**10. How does prompt caching change your design?**
Stable content goes first and changing content last. One early difference loses the cache from that point.

**11. RLHF, DPO, GRPO?**
RLHF trains a reward model on preferences and optimises against it. DPO learns directly from preference pairs, so it's simpler. GRPO is a reinforcement method that compares a group of sampled answers, useful when answers can be scored.

**12. How do you cut an LLM bill in half?**
Measure where tokens go. Then trim context, cache prefixes, route easy requests to a small model, cap output, and batch offline work. Check quality after each change.

**13. How do you guarantee valid JSON?**
Use the provider's structured output or constrained decoding, validate with Pydantic, and retry with the error message. Then validate the *meaning*, since a valid shape can hold wrong values.

**14. What is mixture of experts?**
A router sends each token to a few expert sub-networks. Compute per token falls, but memory doesn't, because all experts must be stored.

## RAG

**15. Walk me through a RAG pipeline.**
Ingest: parse, chunk, add metadata and permissions, embed, index. Query: rewrite, filter by permission, hybrid search, rerank, answer with citations, check. I evaluate retrieval and generation separately.

**16. How do you choose chunk size?**
By experiment. Start with structure-aware chunks of about 300 to 800 tokens, and compare recall@k on a labelled set. Small chunks are precise, large ones hold context, and parent-child retrieval gives some of both.

**17. Why can't it find "INV-20391"?**
Embeddings capture meaning, and an id has almost none. Add BM25 or an exact filter and merge with rank fusion.

**18. Bi-encoder or cross-encoder?**
A bi-encoder embeds separately and scales to millions. A cross-encoder reads both together and is more accurate but slow. Retrieve with the first, rerank with the second.

**19. Why RRF instead of adding scores?**
BM25 and cosine scores use different scales. RRF uses only rank, so nothing needs normalising.

**20. The answer is wrong. How do you debug it?**
Look at the retrieved text. Right passage missing: a parsing, chunking or search problem. Present but ranked low: reranking. Present and high but answer wrong: prompt or model. Then add the case to the eval set.

**21. How do you evaluate RAG?**
Retrieval: recall@k, MRR or nDCG on labelled questions. Generation: faithfulness, relevance, correct refusals. Include questions with no answer in the corpus.

**22. How do you enforce document permissions?**
Store access rules with each chunk and filter inside the search query, using the verified user. Sync changes fast, and test revocation. Never rely on the prompt.

**23. HNSW in one minute?**
A graph with layers. Sparse upper layers get you close and the bottom layer refines. More links and wider search raise recall and cost. It's approximate, so measure recall against exact search.

**24. How do you change embedding models in production?**
Vectors from different models can't be compared. Build a second index, evaluate both, switch traffic gradually, keep the old one for rollback.

**25. How do you keep the index fresh?**
Detect changes by event or hash, update only those chunks, remove deleted ones, and monitor the lag.

**26. Tables and scanned PDFs?**
Use layout-aware parsing or a vision model, keep tables whole with their headers, and send exact numeric questions to SQL, not vector search.

**27. When is agentic RAG worth it?**
When questions need several sources or steps. It adds delay, cost and variation, so I'd route only hard questions there and cap the steps.

**28. HyDE: when does it hurt?**
When the model's guess is confidently wrong, as with your company's internal terms. It then searches for the wrong thing.

**29. Users ask in Hinglish. What changes?**
Multilingual embeddings tested on romanised text, keyword search with spelling variants, possibly a translated second query, and an eval set in the languages people use.

**30. What do you do when recall@5 is 60%?**
Read the misses and group them: bad parsing, bad chunks, vocabulary mismatch, vague question. Fix the largest group. Check recall@50 too: if that's 95%, a reranker is the answer.
