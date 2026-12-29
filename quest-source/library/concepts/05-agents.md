# 5. Agents and multi-agent systems

**Agent:** a model that chooses its own next step, using tools in a loop, until the goal is met or a limit is hit.
**Workflow:** steps you fixed in code, some of which call a model.

**Use the simplest thing that works:** one prompt → prompt with retrieval → workflow → single agent → several agents. Each step adds cost and ways to fail. If you can draw the flowchart, build the flowchart.

## The five parts

**Model** (decides), **tools** (act), **context** (what it sees), **memory** (what lasts) and **loop** (runs until done). Everything around the model is the **harness**. Improving the harness often helps more than changing the model.

```python
while steps < MAX_STEPS and cost < MAX_COST:
    reply = model(messages, tools)
    if not reply.tool_calls:
        return reply.text
    for call in reply.tool_calls:
        messages.append(run_safely(call))     # validate, authorise, time out, log
raise LimitReached
```

## Workflow patterns

- **Prompt chaining:** A then B, with a check between
- **Routing:** classify, then send to a specialist
- **Parallelisation:** split the work, or run it several times and vote
- **Orchestrator-workers:** a lead splits up work it couldn't predict in advance
- **Evaluator-optimiser:** one writes, another critiques, repeat with a limit

## Reasoning patterns

- **ReAct:** think, act, observe, repeat
- **Plan-and-execute:** write a plan first. Store **plans as data** (a list or graph) so you can check, resume and run independent steps in parallel (**DAG execution**)
- **Replanning:** update the plan when results surprise you
- **Reflection:** review its own output. Works best with an outside signal, such as failing tests

## Tool design *(most agent quality comes from here)*

- Few tools, each matching an **intent** (`refund_order`), not every API endpoint
- Clear names, described parameters, examples, and **when not to use it**
- Return only what's needed. A 10,000-line result ruins the context
- Errors that teach: "date must be YYYY-MM-DD, you sent 5/3"
- **Idempotent** writes, timeouts, and a dry-run option for dangerous actions
- **Parallel calls** when independent. **Dynamic loading** when there are many tools

## Why agents fail

- **Compounding errors:** 95% per step over 20 steps is only about 36% overall. Shorten chains and check midway.
- Loops, wrong tool, invented arguments, giving up early, claiming success falsely, drifting from the goal
- **Reliability controls:** step, time and cost limits, loop detection, validation, retries, checkpoints, fallbacks, human handover

**pass@k and pass^k:** pass@k is the chance that at least one of k tries works. **pass^k** is the chance that *all* k work, which is what customers feel. At 80%, pass^3 is about 51%.

## Long-running agents

- **Checkpoint and resume:** save state after each step, for example LangGraph with a Postgres checkpointer. Make sure replayed steps don't repeat their side effects.
- **Progress files:** a written to-do and notes file outlives the context window.
- **Human in the loop:** pause before anything costly or irreversible. Show exactly what will happen. Too many prompts and people approve without reading.
- **Autonomy levels:** suggest → act with approval → act and report → act alone. Raise the level per action, with evidence.

## Multi-agent systems

**Reasons to split:** separate contexts, parallel work, different permissions, or independent review.
**Reasons not to:** more tokens, more delay, lost information at each handover, harder debugging.

| Pattern | How it works | Good for |
|---|---|---|
| Supervisor (manager) | One agent delegates and combines | Most cases, start here |
| Sequential | Each passes to the next | Pipelines |
| Parallel | Work at once, then merge | Research |
| Hierarchical | Supervisors of supervisors | Very large jobs |
| Handoff | Control moves to a specialist | Customer support |
| Peer-to-peer, debate | Agents discuss and vote | Rarely worth it |

- **Shared or isolated state:** shared is easier to coordinate but one bad entry spreads. Prefer isolated work and structured results.
- **Guards across handoffs:** re-check permissions at each handover. Never assume the previous agent did.
- **A2A (Agent2Agent):** a protocol for agents to talk to other agents. MCP connects an agent to tools.

## Frameworks

| Framework | Pick it when |
|---|---|
| No framework | You're learning, or the loop is simple |
| **LangGraph** | You need explicit state, branching and resume. The one most often named in posts |
| **OpenAI Agents SDK** | Light handoffs and tracing |
| **Claude Agent SDK** | You want Claude Code's harness for file and code work |
| CrewAI | Quick role-based prototypes |
| AutoGen, Semantic Kernel | Older Microsoft projects. Check Microsoft's current recommendation before starting something new |

Learn **one** well. Interviewers care about the loop, not the library.

**A Claude Code agent team**: `CLAUDE.md` for rules, `settings.json` for permissions, `hooks/` for automatic checks, `agents/` for planner, researcher, builder, reviewer and router, `skills/` for reusable know-how, `memory/` for lessons.

**Run** `projects/starter-code/02_agent_loop.py`.

## Frameworks in posts, and what to say

LangChain, LangGraph and LlamaIndex appear by name in roughly one in ten AI engineering posts. Learn the loop without one first, then build one agent in **LangGraph**, and be able to compare.

| Name | Known for |
|---|---|
| LangChain | Ready-made connectors and simple agents |
| LangGraph | State, branches, pauses and resume |
| LlamaIndex | Document loading and retrieval |
| Microsoft Agent Framework | Azure teams. Replaces Semantic Kernel and AutoGen |
| OpenAI Agents SDK, Google ADK, Claude Agent SDK | Each vendor's own kit |
| CrewAI | Quick role-based demos |

**A good interview answer:** "I wrote the loop myself, then used LangGraph for saved state and approvals. I'd skip a framework for a single tool call."

**Computer-use agents** control a browser or desktop from screenshots. They're flexible, slow and easy to trick with text on a page. Prefer an API, run them in a sandbox, and require approval before anything is sent or bought.
