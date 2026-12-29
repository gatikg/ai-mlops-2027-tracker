# 1. Python, backend and Git

**Why first:** an AI feature is mostly an ordinary backend with one slow, expensive and unpredictable dependency.

## Python you actually need

- **Virtual environments and `uv`:** isolate each project's packages. `uv` is a fast tool that creates the environment and locks versions.
- **Type hints and Pydantic:** Pydantic checks data at runtime against a class. It is how you make sure a model's JSON output has the fields you expect.
- **`async` / `await`:** lets one process wait on many network calls at once. Model calls are mostly waiting, so this matters. It does **not** speed up heavy computation.
- **Generators:** produce values one at a time. Used for streaming tokens and large files.
- **Testing with `pytest`:** test the deterministic parts normally, and test model behaviour with evals.

## APIs

- **HTTP and REST:** `GET` reads, `POST` creates, `PUT` replaces, `PATCH` edits, `DELETE` removes. Status codes: 2xx fine, 4xx caller's mistake, 5xx server's mistake. `429` means slow down.
- **FastAPI:** Python framework built on type hints. Validates input and writes API docs for you.
- **SSE and WebSockets:** Server-Sent Events push text one way, from server to browser, which suits token streaming. WebSockets go both ways, for voice or live collaboration.
- **Webhooks:** another service calls *you* when something happens. Verify the signature and expect duplicates.
- **CORS:** a browser rule about which websites may call your API. It isn't a security wall for your server.

## Auth

- **Authentication** is who you are. **Authorisation** is what you may do.
- **JWT:** a signed token carrying claims. Anyone can read it, so never put secrets inside. Keep it short-lived.
- **OAuth 2.0:** lets an app act for a user without seeing their password.
- **Row-level security:** the database itself filters rows by user. It is a strong safety net for multi-customer apps, because a forgotten `WHERE` clause can't leak data.

## Data

- **PostgreSQL:** the sensible default. With `pgvector` it also stores embeddings.
- **Indexes:** speed up reads, slow down writes. Check with `EXPLAIN ANALYZE`.
- **Transactions (ACID):** a group of changes that all happen or none do.
- **SQL or NoSQL:** use SQL unless you have a clear reason, such as huge simple key lookups or truly free-form documents.
- **Redis:** in-memory store for caching, rate limits and queues.

## Reliability patterns

- **Timeouts:** every network call needs one.
- **Retries with exponential backoff and jitter:** wait 1s, 2s, 4s plus a random bit. Only retry errors that might pass, like `429` and `503`.
- **Idempotency keys:** the caller sends a unique key so that a repeated request doesn't charge twice. Essential when agents retry tools.
- **Rate limiting:** token bucket is the usual answer. It allows short bursts at a fixed average rate.
- **Message queues and background jobs:** accept the request, return a job id, work later. Right for anything over a few seconds.
- **Backpressure:** when work arrives faster than you can do it, say no early or queue with a limit, so you don't collapse.
- **Circuit breaker:** stop calling a failing service for a while.
- **Bulkhead:** give each feature its own pool of connections, so one failure can't sink the others.
- **Saga:** for a multi-step job across services, define an undo step for each step. If payment succeeds but shipping fails, refund.
- **CQRS:** separate the write path from the read path. In RAG, ingestion and querying scale differently, so split them.

## Operations

- **Docker:** packages your app and its dependencies. Order the Dockerfile so dependencies are cached before your code.
- **CI/CD:** on every push, run tests, build and deploy.
- **Linux basics:** `ssh`, `grep`, `ps`, `df`, `curl`, permissions, environment variables.
- **Logs, metrics, traces:** what happened, how much, and where the time went.

## Git, properly

| Need | Command |
|---|---|
| Start work | `git switch -c feature/reranker` |
| See changes | `git diff`, `git diff --staged` |
| Choose parts to commit | `git add -p` |
| Fix last commit | `git commit --amend` (before pushing) |
| Update your branch | `git fetch && git rebase origin/main` |
| Undo a pushed commit | `git revert <sha>` |
| Undo local commits, keep work | `git reset --soft HEAD~1` |
| Find lost work | `git reflog` |
| Find the breaking commit | `git bisect start` |
| Park work | `git stash push -m "wip"` |
| Two branches at once | `git worktree add ../app-fix fix/bug` |

- **Merge** keeps history as it happened. **Rebase** rewrites your commits on top of the latest code for a straight line. Don't rebase branches other people use.
- **Worktrees** give each coding agent its own folder and branch, so they don't overwrite each other.
- **Good commits** say why: `fix: retry 429s with jitter (batch job lost 3% of rows)`.
- **Never commit** `.env`, keys, data or model weights. If a key leaks, **revoke it first**. Deleting the commit isn't enough.
- **GitHub Actions** is free CI for public projects.
- **Your profile:** pin 3 or 4 projects. Each README needs what it does, a picture, how to run it, results with numbers, and what you'd improve.

**Build:** a URL shortener with Postgres, Redis rate limiting and a background job that counts clicks. It covers most of this page.
