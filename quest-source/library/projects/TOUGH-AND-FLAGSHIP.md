# Tough and flagship projects

The MCP upgrade checker is Project 7 in your plan. Everything else here is a **boss**: optional, tough, and only after the level it names. **Pick two projects, not all of them.**

## Flagships: built for other people

### Flagship A. MCP upgrade checker
**Project 7** · version 0.1 in level 8, launch in level 12 · Python, published on PyPI, plus a GitHub Action

MCP changed a lot in July 2026, and another release is targeted for 30 March 2027. Server owners need to know what to fix.
1. Extend `starter-code/05_mcp_upgrade_check.py`: more languages, fewer false alarms
2. Each finding gives the file, the line, the reason, the fix and a link to the spec
3. Add live checks: start the server and confirm how it responds
4. Exit codes and a GitHub Action, so it runs on every pull request
5. Test on 20 public servers and measure false alarms by hand

**First, search for existing tools,** including the official conformance tests. If one covers this, contribute to it, and call that a win.
**Measure:** precision on labelled findings, servers checked, outside users.
**Be polite:** if you find a security problem in someone's server, tell them privately.

### Flagship B. Production AI labs
**Boss** · after level 7 · Python, pytest, GitHub Actions

"Fork it, fix the broken system, and let the tests tell you when you're done." Twenty labs of 30 to 60 minutes. No API key, and it runs on a normal laptop.

| Group | Example labs |
|---|---|
| RAG | Find why recall collapsed. Stop one tenant seeing another's documents |
| Agents | Make a refund safe to retry. Break an endless loop |
| Evals | Catch the regression an average hides. Fix a biased judge |
| ML | Find the leaked column. Tell drift from a broken pipeline |
| Ops | Fix a crash loop. Roll back a bad release |

**What makes it good:** every lab starts from a realistic failure, tests explain what's wrong without giving the answer, and solutions sit on a separate branch.
**Launch with 8 excellent labs,** then add one a week. Invite others to write labs.
**Measure:** people who finish a lab, and where they give up.

## Tough projects

### 13. Inference platform on Kubernetes
**For:** MLOps and platform roles · vLLM, Gateway API Inference Extension or llm-d, Prometheus, Terraform
1. Serve a small open model on two or more replicas
2. Compare round-robin with cache-aware routing on the same traffic
3. Autoscale on queue length, and measure cold starts
4. Kill a replica during a load test
**Measure:** p95 time to first token, tokens per second, cost per million tokens, before and after.
**Cost:** needs rented GPUs. Build on `kind` with a simulated model server first, and rent only for the final tests.

### 14. Identity and delegation for agents
**For:** security-minded AI and platform roles · OAuth, Keycloak, FastAPI, MCP
1. Each agent has its own identity and short-lived tokens
2. A sub-agent gets *fewer* rights than its parent, through token exchange
3. Every action is logged as "agent X, for person Y"
4. Revoking the parent stops the children
**Measure:** pass a written list of attacks, such as stolen tokens, privilege growth and replay.

### 15. A small language model from scratch
**For:** ML engineering and research-leaning roles · PyTorch
1. Tokeniser, attention, training loop, sampling
2. Add a KV cache and prove the output is unchanged
3. Add speculative decoding with a smaller draft model
4. Explain every tensor shape
**Measure:** validation loss, tokens per second with and without the cache.
**Honest framing:** it's for understanding, not for competing.

### 16. Training environment for agents
**For:** post-training and applied research roles · PyTorch, TRL, a small model
1. Build a small task with automatic scoring, such as repairing broken SQL
2. Baseline with prompting, then supervised fine-tuning, then GRPO
3. **Look for reward hacking:** the model finding a cheap way to score. Document an example
**Measure:** success on held-out tasks against both baselines.

### 17. Self-healing operations agent, with brakes
**For:** SRE and MLOps roles · Kubernetes, Prometheus, an LLM, MCP
1. Plant ten kinds of fault in a test cluster
2. The agent investigates with read-only tools and proposes a fix
3. One safe fix may run automatically, within a rate limit and circuit breaker
4. Compare with a simple script that restarts things
**Measure:** correct diagnosis rate, time to recover, **harmful actions (target zero)**.

### 18. Real-time fraud system
**For:** ML and data engineering roles · Kafka, a stream processor, Redis, LightGBM
1. Same feature code for training and live use
2. Delayed labels and rules plus model
3. Reviewer queue ordered by expected loss
4. Replay a day of traffic at ten times the speed
**Measure:** p99 decision time, fraud caught at a fixed false-alarm rate, feature mismatch between training and live.

### Voice assistant over all your projects
**For:** AI engineer roles, and a memorable demo · WebSockets, a speech service, your agents
1. Speech in and out, streamed, with interruption handled
2. It can use your forecast, document search and agent
3. Show each tool call on screen as it happens
4. Load test with 50 callers
**Measure:** gap between turns, tasks completed, cost per conversation.

**Which two?** MLOps and cloud: 13 and 17. AI engineer: 14 and 16. ML engineer: 15 and 18. **To stay open to all of them:** the labs and 14.

## Small builds

One to three days each, between levels. Every one needs a README, a test and one sentence on what you learned.

1. Token bucket rate limiter with a load test
2. Semantic cache that shows when it gives a *wrong* hit
3. Structured extraction from invoices, with totals checked
4. Text-to-SQL with a read-only account and row limits
5. Small dbt and DuckDB pipeline with data tests
6. A/B test calculator that warns about peeking
7. Two agents talking over A2A
8. Tracing for an LLM app with OpenTelemetry
9. Terraform module for a small, cheap app
10. GitHub Action that comments the cost change of a prompt edit

Good ones can become labs in Flagship B.
