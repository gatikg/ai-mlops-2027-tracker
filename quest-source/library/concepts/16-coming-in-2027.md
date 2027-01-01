# 16. What's coming in 2027

Checked on **1 January 2027**. Predictions about AI often fail, so each item is marked by how sure it is. New items go into the [2027 slots](../PLAN-30-SEP-2027.md), so the 12 levels don't move.

## Dated or already under way

| What | When | Why you care | What to build |
|---|---|---|---|
| [MCP's next release](https://modelcontextprotocol.io/development/roadmap) | 30 March, then 28 September. [The list](https://voting.modelcontextprotocol.io/p/releases/2027-03-30) locks on 15 January, and test libraries arrive on 13 February | Priorities: servers that push events, agent identity, tools discovered as needed, cleaner tool results | Flagship A |
| [Agent standards under one foundation](https://dev.to/kanukkr/ai-agent-standards-in-december-2026-mcp-agent-skills-a2a-and-the-new-interoperable-context-3d2b) | Now | MCP, A2A (agent to agent), Agent Skills and AGENTS.md now share a neutral home | Add an AGENTS.md to every repo. Connect two agents with A2A |
| [AWS ML Engineer exam, new version](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/) | 14 January | Old study material goes stale | Optional boss exam |
| [Azure's agentic DevOps exam](https://kodekloud.com/blog/devops-cloud-ai-certifications/) (AZ-401) replaces AZ-400 | 1 February | Shows where DevOps is heading | Optional |
| [EU AI Act, stand-alone high-risk systems](https://www.whitecase.com/insight-alert/eu-agrees-digital-omnibus-deal-simplify-ai-rules) | 2 December 2027 | Companies selling to Europe need logs, documentation and human oversight | Write a model card and risk record for Projects 1 and 4 |
| India's DPDP duties | Around mid-May 2027 | Consent, deletion and breach reporting become daily engineering work | Data map and deletion test in Project 3 |

## Likely to matter more

**Evals as someone's job.** Benchmarks wear out: [models scoring about 80% on a well-known coding test fell to about 23% on its harder successor](https://medium.com/@cihatyldz/five-things-that-will-actually-change-in-ai-engineering-in-2027-73e52ad2d317). Employers need people who can test on *their* tasks. → Project 3

**Agent identity.** Today many agents borrow a person's full access. The direction is each agent having its own identity, with short-lived, narrower rights for sub-agents. *Terms:* workload identity, token exchange (RFC 8693), DPoP (proves the sender owns the token). → Tough project 14

**Cost per finished task.** Not cost per token: include retries, review time and failures. → Report it in every project

**Limits on autonomous agents.** Rate limits, approval gates and **circuit breakers** (stop after repeated failures). → Tough project 17

**A clear-out.** Gartner is quoted as expecting over 40% of agentic AI projects to be cancelled by the end of 2027. People who can say why a project should or shouldn't exist will be useful.

**Serving on Kubernetes.** Cache-aware routing, separate prefill and decode, tiered caches. [llm-d](https://www.cncf.io/blog/2026/03/24/welcome-llm-d-to-the-cncf-evolving-kubernetes-into-sota-ai-infrastructure/) is a good project to watch. → Tough project 13

**Shared tracing format.** OpenTelemetry's generative AI conventions were [still not marked stable in July 2026](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke). Use them, but keep names in one file so changes are easy.

## Research to follow, not chase

- **Reinforcement learning environments:** practice worlds with automatic scoring, used to train agents → Tough project 16
- **Continual learning:** models that keep learning after release without forgetting
- **[World models](https://cameronrwolfe.substack.com/p/agentic-world-models):** models that predict what an action will do before taking it
- **Small and on-device models:** cheaper and private, and practical on a laptop → Project 6
- **Robots using vision-language-action models:** follow only if it excites you

## Your monthly hour

1. Read the changelog of tools you *actually use*
2. Skim one good newsletter and one paper summary
3. Read ten current job posts and note new words
4. Ask of each new thing: **who needs it, does it replace something, and will it still matter in six months?**
5. Choose **one** to try for an evening. Write three sentences: what it does, what broke, whether you'd use it

**Slot rule:** something new goes into the next empty 2027 slot, and only if it appears in several job posts or a tool you use adopts it. The 12 levels stay as they are.
