# 4. RAG: retrieval-augmented generation

**The idea:** look up relevant text first, then ask the model to answer from it. Use it for private, changing or citable knowledge.

**RAG or fine-tuning?** RAG changes what the model *knows*. Fine-tuning changes how it *behaves*. If the whole corpus is small, skip both and put it in the prompt with caching.

## The pipeline

```
Ingest:  files → parse → clean → chunk → add metadata → embed → index
Query:   question → rewrite → retrieve (keyword + vector) → rerank → build prompt → answer + citations → check
```

Most failures happen at parsing and retrieval, not in the model. **Look at what was retrieved before you touch the prompt.**

## Five levels *(each fixes the last one's problem)*

| Level | Adds | Problem it still has |
|---|---|---|
| 1. Naive | Fixed chunks, embeddings, top 3 | Cuts sentences and tables in half |
| 2. Smart chunking | Headings, overlap, metadata filters | Misses exact codes such as order ids |
| 3. Hybrid + reranker | Keyword search, vector search, reranking | Messy or vague user questions |
| 4. Query transformation | Rewriting, splitting into sub-questions | Questions needing several hops |
| 5. Agentic | The model picks sources and loops until it has evidence | Slow, costly, harder to test |

Don't jump to level 5. Measure where you fail, then climb one step.

## Parsing and chunking

- **Parsing:** PDFs hide tables, columns and headers. PyMuPDF for digital text, OCR for scans, a layout-aware or vision model for complex pages.
- **Chunk size:** start near 300 to 800 tokens with 10 to 15% overlap, then test. Small chunks find precisely, large ones carry context.
- **Structure-aware:** split on headings and paragraphs. Keep tables whole.
- **Parent-child:** search small chunks, but give the model the larger section around the hit.
- **Contextual retrieval:** add a sentence to each chunk saying where it comes from ("From the 2026 refund policy, section 3") before indexing.
- **Metadata:** source, date, section, language, **permissions**.

## Search

- **Dense (vector) search:** finds meaning. Weak on ids, names and rare terms.
- **BM25 (keyword) search:** scores exact words, with rare words worth more. Weak on synonyms.
- **Hybrid:** run both and merge. **Reciprocal Rank Fusion** adds `1 / (60 + rank)` from each list, which avoids comparing scores on different scales.
- **Reranking:** a cross-encoder re-scores the top 20 to 100. Often the best single upgrade.
- **ColBERT (late interaction):** keeps one vector per token instead of one per passage. More precise, much more storage.
- **HNSW:** a layered graph for approximate nearest neighbours. `M` and `ef_construction` set build quality, `ef_search` trades speed for recall.
- **IVF:** groups vectors in clusters and searches a few. Uses less memory.
- **pgvector or a dedicated vector database?** Start with pgvector if you already use Postgres. Move when scale or filtering demands it.
- **Filtering trap:** filtering after an approximate search can leave too few results. Check recall *with* filters on.

## Better queries

- **Query rewriting:** turn "what about the other one?" into a full question using the history.
- **Decomposition:** split a compound question.
- **HyDE:** ask the model to draft a hypothetical answer, then search with that. Helps short queries, can mislead on facts.
- **Hindi and Hinglish:** use a multilingual embedding model, test romanised text separately, and consider translating the query as a second search.

## Advanced forms

- **GraphRAG:** builds a graph of entities and links. Good for "how are these connected" and whole-corpus themes. Expensive to build and keep fresh.
- **Agentic RAG:** retrieval becomes a tool the model calls as often as needed. Set limits on steps and cost.
- **Multimodal RAG:** retrieve images or page screenshots as well as text.

## Production concerns

- **Freshness:** re-index only what changed (compare hashes), and handle deletions. Decide how stale is acceptable.
- **Permissions:** filter by the user's access **inside the search query**. Asking the model to keep secrets isn't access control.
- **Changing the embedding model** means re-embedding everything. Build the new index alongside and switch over.
- **Grounding and refusal:** answer only from sources, cite them, and say when the answer isn't there.

## Measuring it

Separate the two halves:

| Part | Metric | Question it answers |
|---|---|---|
| Retrieval | **Recall@k** | Did we find what was needed? Watch this first |
| Retrieval | **Precision@k** | How much of it was relevant? |
| Retrieval | **MRR** | How high was the first right result? |
| Retrieval | **nDCG** | Is the whole order good? |
| Answer | **Faithfulness** | Is each claim backed by the sources? |
| Answer | **Relevance** | Did it answer the question? |
| Answer | **Refusal accuracy** | Did it decline when it should? |

**Run** `projects/starter-code/01_rag_eval.py` to see keyword, vector and hybrid search compared.
