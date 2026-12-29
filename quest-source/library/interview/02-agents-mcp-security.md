# Interview: agents, MCP, evals and security

The twelve marked ★ come up most often.

## Agents

**1. Agent or workflow?**
If I can write the steps down in advance, a workflow: cheaper, testable, predictable. An agent when the path depends on what it finds.

**2. Write the agent loop.**
Call the model with messages and tools. If there are no tool calls, return. Otherwise validate, authorise and run each, append the results, repeat. Stop on step, cost or time limits.

**3. ★ How would you design a multi-agent system for a real problem?**
First show that one agent isn't enough. Then: a supervisor plans and delegates, workers have narrow tools and clean contexts, results come back as structured data, a checker verifies, state is saved, risky actions need approval. I'd name the metric that proves it beats one agent.

**4. ★ How do agents communicate and share state?**
Through structured messages, a shared store or graph state. I prefer isolated work with typed results, because shared context spreads errors. Large outputs go in files and agents pass references.

**5. ★ Centralised or decentralised orchestration?**
Centralised by default: easier to debug, limit and secure. Decentralised when agents belong to different teams or a single point would bottleneck. The price is harder tracing and termination.

**6. ★ How do you handle tool failures and retries?**
Sort errors first. Temporary ones: retry with backoff and jitter. Bad arguments: return a helpful message so the model can correct itself. Permission errors: stop. Writes need idempotency keys, or a retry might act twice.

**7. ★ How would you evaluate agents?**
Check the final state, not what the agent says. Add tool-call accuracy, steps, cost and time. Run each task several times and report pass^k. Read the traces of failures.

**8. ★ How do you prevent hallucinations in a multi-agent setup?**
Require evidence with every claim, pass sources and not just summaries, and check with a separate agent or rule that sees the original source. Agents agreeing with each other isn't proof.

**9. ★ How do you ensure security and avoid prompt injection?**
Assume injection succeeds sometimes. Limit permissions, separate untrusted content from powerful tools, control outbound traffic, approve irreversible actions, and re-check permissions at each handoff.

**10. ★ How do you handle cost and latency at scale?**
Route by difficulty, cache prefixes, run independent work in parallel, trim context, set budgets per task, and stop early when done. Watch cost per *successful* task.

**11. ★ Several agents or one?**
Several give isolation, parallelism and specialisation. They cost more tokens and lose information at handovers. Good for broad research, poor for tightly linked work.

**12. ★ How do you add a human for critical decisions?**
Pause and save state before the action, show exactly what will happen and why, allow edit, approve or reject, then resume. Set rules by impact and reversibility, so people aren't asked about everything.

**13. ★ What monitoring would you implement?**
A trace per task with spans for each model and tool call. Metrics: success, cost, p95 time, loop rate, tool errors, escalations. Alerts on sudden changes, and a sample graded daily.

**14. ★ Design a coding agent or a support agent.**
See the walkthroughs in `concepts/12-ai-system-design.md`. For coding: isolated worktree, plan, edit, run tests, fix, open a pull request. Humans merge.

**15. Each step works 95% of the time. What about 20 steps?**
0.95²⁰ ≈ 36%, if steps are independent. So shorten the chain, add checks and make steps recoverable.

**16. An agent loops forever. What now?**
Short term: step limits and detection of repeated calls. Root cause: usually an unclear tool error, a missing stop condition, or lost context.

**17. Context window fills up on a long task?**
Remove old tool output, summarise with decisions and open items kept, write notes to files, or hand parts to subagents.

**18. What makes a good tool?**
It matches a user intent, has clear names and parameters, returns little, explains errors, and is safe to repeat.

**19. How do you design memory?**
Decide what's worth remembering, keep the source and date, retrieve only what's relevant, let users see and delete it, and handle contradictions. Treat stored memory as a place attackers can write to.

## MCP

**20. What problem does MCP solve?**
It turns N×M custom integrations into N+M by giving apps and tools a shared protocol.

**21. What changed in the July 2026 specification?**
The core became stateless: no handshake or session header, with details on each request. Any server copy can respond. Tasks became an extension, and roots, sampling and logging are deprecated.

**22. When would you not use MCP?**
One app with one integration. A normal function is simpler. For coding agents a command-line tool may also use less context.

**23. Main MCP risks?**
Poisoned tool descriptions, servers that change after approval, over-broad tokens, and dangerous combinations of tools.

**24. How do you make an MCP server multi-tenant?**
Take the tenant from the verified token, apply it in every query, add row-level security as a second barrier, and test cross-tenant access.

## Evals and security

**25. You have no labelled data. Where do you start?**
Gather 30 to 50 realistic cases, run them, read every output, and group the failures. Write checks for the largest groups.

**26. How do you trust an LLM judge?**
Compare it with human labels, on both real failures and real passes. Narrow the rubric to pass or fail, swap the order in comparisons, and recheck when the judge model changes.

**27. Your new prompt scores 88% against 84% on 50 cases. Ship it?**
Not on that alone, since it's two cases. Compare case by case, run repeats, add cases, check for regressions, then canary.

**28. Offline scores rose and users are less happy. Why?**
The set doesn't match real traffic, the metric misses what they value, delay got worse, or the judge prefers a style. Sample real conversations.

**29. What is the lethal trifecta?**
Private data, untrusted content and a way to send data out, in one agent. Break one link.

**30. "Just tell the model not to do it": what's wrong with that?**
Prompts influence, they don't enforce. Hard rules belong in code, permissions and network controls.

**31. Direct or indirect injection: which worries you more?**
Indirect. The attacker needs no access to the user, only to something the agent will read.

**32. How would you red-team this?**
List assets and entry points, write attacks for each, automate them, report attack success and normal success, and re-run on each release.
