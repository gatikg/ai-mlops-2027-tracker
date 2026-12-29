# 9. AI security and guardrails

**Assume the model can be tricked.** Design so that a tricked model can't do much harm.

## Prompt injection

- **Direct:** the user types "ignore your rules".
- **Indirect:** the instruction hides in something the agent reads, such as a web page, email, PDF or code comment. This is the serious one, because the victim did nothing wrong.
- **Jailbreak:** getting the model to break its own safety training. Related, but a different target.

There is **no complete fix**, because the model reads instructions and data through the same channel. Use layers.

## The lethal trifecta

Danger appears when one agent has all three:
1. Access to **private data**
2. Exposure to **untrusted content**
3. A way to **send data out**

Remove one. For example, an agent that reads the web and your files should have no unrestricted network access.

## OWASP Top 10 for LLM applications, 2026

The list was updated in 2026, so older posts have a different order.

| # | Risk | Main defence |
|---|---|---|
| 1 | Prompt injection | Least privilege, isolation, approval |
| 2 | Sensitive information disclosure | Access checks in retrieval, redaction |
| 3 | **Excessive agency** (up from 6) | Fewer tools, narrow scopes, limits |
| 4 | Supply chain | Pin and scan models and packages |
| 5 | Data and model poisoning | Trusted sources, provenance |
| 6 | Unbounded consumption (up from 10) | Quotas, budgets, timeouts |
| 7 | Misinformation | Grounding, citations, review |
| 8 | Hidden context exposure | Keep no secrets in prompts |
| 9 | Vector and embedding weaknesses | Per-tenant isolation |
| 10 | Improper output handling | Treat output as untrusted input |

Source: [Cloud Security Alliance](https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters)

**There's a separate list for agents**, [ASI01 to ASI10](https://genai.owasp.org/top-10-for-agentic-applications-2026/): goal hijack, tool misuse, identity and privilege abuse, supply chain, unexpected code execution, memory poisoning, insecure communication between agents, cascading failures, human trust exploitation, rogue agents.

## Defences that hold

- **Least privilege:** the agent acts with the *user's* permissions, never an administrator's
- **Enforce rules in code.** A prompt saying "never refund over ₹5,000" is a wish. An `if` statement is a rule
- **Sandbox** code execution, with no network by default (**egress control**)
- **Human approval** for irreversible actions, showing the exact details
- **Dual-LLM pattern:** a quarantined model reads untrusted text and has no tools. A privileged model plans and never sees that text raw
- **Validate output** before a database, shell or browser uses it. Use parameterised SQL and escape HTML
- **Budgets and rate limits** per user
- **Input and output filters** help, but attackers get round them. Never your only layer
- **Audit logs** and a kill switch

## Privacy

- **PII detection:** Microsoft Presidio finds and masks personal data. Test it on local formats such as Aadhaar and PAN numbers.
- **PII in traces:** redact before logging, limit access, set expiry.
- **Differential privacy:** adds noise so that no single person's record can be inferred. It costs accuracy.
- **India's DPDP Act 2023:** consent or another lawful basis, clear purpose, security safeguards, breach notices, and rights to correct and erase. Read current rules for dates and details. This isn't legal advice.
- **EU AI Act:** duties depend on risk level. Relevant if you serve EU users.

## Red teaming

Attack your own system. Report **attack success rate** = successful attacks ÷ attempts, before and after each defence. Report normal task success too, since a system that refuses everything is "secure" and useless.

**Build:** plant an instruction in a document your agent reads. Show it working, add defences, show the numbers.
