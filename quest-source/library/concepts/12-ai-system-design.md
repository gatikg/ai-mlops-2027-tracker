# 12. AI system design

## A 40-minute structure

1. **Clarify (5 min):** users, volume, delay target, cost of a wrong answer, data sensitivity, languages
2. **Metrics (3):** business result, quality, delay, cost, safety
3. **Numbers (3):** requests per second, tokens, daily cost
4. **Simple version (5):** the smallest thing that works. Say when you'd skip AI entirely
5. **Architecture (10):** draw ingestion and request paths separately
6. **Deep dive (8):** usually retrieval, evals or permissions
7. **Failure and safety (4):** what happens when the model, the index or a tool is down?
8. **Evals, rollout, next steps (2)**

## The standard picture

```
User → API (auth, limits) → Router ─→ small model (easy)
                              │     └→ large model (hard)
                              ├→ Retrieval: filter by permission → hybrid → rerank
                              ├→ Tools / MCP: validate → authorise → run → log
                              └→ Cache
       → Output checks → Stream to user
All steps → traces → eval sampling → alerts
```

## Worked example: customer support assistant

**Assume:** 100,000 chats a day, 4 turns each = 400,000 model calls. About 4.6 a second on average, so plan for 20 or more at peak.
**Tokens:** 3,000 in and 300 out per call. With made-up prices of $1 and $5 per million: $0.003 + $0.0015 = $0.0045 per call, or **$1,800 a day**. Routing 70% to a model ten times cheaper brings that to about **$670**.
**Design:** classify intent → answers from the help centre through RAG → order lookup by read-only tool → refunds only under a coded limit, otherwise a person approves.
**Safety:** customer id from the login, not the chat. Order notes treated as untrusted.
**Evals:** resolution rate, wrong-refund rate, faithfulness, escalation quality. 200 labelled chats before launch.
**Rollout:** staff suggestions first → 5% of customers → wider.
**Fallback:** if the model is down, show search results and a human queue.

## Other designs to practise

- **Company search with permissions:** sync access rights, filter in the query, handle revocation quickly
- **Coding agent:** isolated worktree, test loop, size limits, pull request as the approval step
- **Document extraction (invoices):** parse → schema → rule checks (totals add up) → low confidence goes to a person
- **Voice assistant:** speech to text, model, text to speech, all streaming. Handle interruptions. Aim for well under a second
- **Text-to-SQL:** meaning layer over tables, read-only account, row limits, show the query
- **Recommendations:** retrieve hundreds → rank → business rules, watch feedback loops
- **Fraud:** streaming features, rules plus model, delayed labels, reviewer queue
- **LLM gateway:** routing, fallback, budgets, cache, logging

## Trade-offs to say aloud

| Choice | You gain | You pay |
|---|---|---|
| One agent or many | Simplicity / separation | Context limits / cost and coordination |
| Central or peer coordination | Control / flexibility | Bottleneck / hard debugging |
| Few tools or many | Accuracy and safety / reach | Reach / confusion and risk |
| Approval or autonomy | Safety / speed | Speed / risk |
| Rules or LLM judge | Repeatable / flexible | Rigid / biased |
| Small or large model | Cost and speed / quality | Quality / cost and speed |
