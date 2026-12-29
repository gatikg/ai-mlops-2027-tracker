# 22. Distributed systems and backend depth

Around one in six AI and ML posts in a November 2026 count named distributed systems. It decides system design interviews.

## The core ideas

- **Networks fail halfway.** You sent a request and heard nothing. Did it run? You can't know, so make it safe to repeat (**idempotency keys**)
- **CAP:** when the network splits, choose between answering with possibly old data and refusing. With no split, the real trade is **speed against consistency**
- **Strong or eventual consistency:** everyone sees the latest write, or they will soon. Payments need the first, like counts don't
- **Replication:** copies for safety and reads. Followers lag, so a user may not see their own update
- **Sharding:** split data by key. A bad key makes a **hot shard**
- **Consensus (Raft):** machines agree on one order of events, using a majority. etcd uses it, and so Kubernetes does too
- **Clocks disagree.** Don't order events by timestamps from different machines

## Queues

- Use one when work is slow, spiky or may be retried
- **At-least-once** delivery is normal, so consumers must tolerate duplicates
- **Dead-letter queue:** where messages go after repeated failure. Someone must watch it
- **Outbox pattern:** save the change and the message in one database transaction, then publish. It prevents "saved but never announced"

## Choosing a database

| Need | Usual choice |
|---|---|
| Most apps | **Postgres** |
| Flexible documents | MongoDB, Cosmos DB, or Postgres with JSON |
| Cache, rate limits, sessions | **Redis** |
| Huge simple lookups | DynamoDB, Cassandra |
| Search | Elasticsearch, OpenSearch, Azure AI Search |
| Vectors | pgvector first. Qdrant, Milvus or Pinecone at scale |
| Analytics | Databricks, Snowflake, BigQuery, DuckDB on a laptop |

**Indexes** speed up reads and slow down writes. **Isolation levels** decide which odd effects concurrent transactions may see.

## Caching

Decide what the key is, how long it lives, and what clears it. Include the user or tenant in the key, or you'll serve one person's data to another. **Cache stampede:** a popular item expires and everyone recomputes it at once. Lock it, or refresh early.

## How services talk

| Style | Good for |
|---|---|
| **REST** | Public APIs, simple and easy to debug |
| **gRPC** | Fast calls between internal services, strict types |
| **Server-sent events** | Streaming tokens one way |
| **WebSocket** | Two-way and live, such as voice |
| **Webhook** | "Tell me when it's done" |
| **GraphQL** | Clients that choose their own fields |

## Staying up

Timeouts on every call. Retries with growing, random waits, and only for errors worth retrying. **Circuit breaker**, bulkhead, rate limit, load shedding, graceful degradation. Load test with Locust or k6, and report p95 and p99, not the average.

## Coding interviews

Learn patterns, not 500 problems. About 60 to 80 cover it: hash maps, two pointers, sliding window, stack, binary search, trees and graphs (BFS, DFS), heap, intervals, and basic dynamic programming. Say your plan and its complexity before typing. AI roles also ask you to write a retry wrapper, a rate limiter, an LRU cache, or top-k search.

## Other languages

- **TypeScript and a little React:** enough to put a usable screen on a demo. Streamlit is fine at first
- **Java, C++, Go, Rust:** be able to read them. Learn one only if a role you want needs it
- **R:** only for research-heavy or statistics teams
