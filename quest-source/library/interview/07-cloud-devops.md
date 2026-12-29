# Interview: cloud, Kubernetes and DevOps

**1. A pod is in CrashLoopBackOff. What do you do?**
`describe` for events and exit code, then `logs --previous`. Common causes: bad settings, a missing secret, a failing dependency, an aggressive liveness probe, or memory (exit code 137).

**2. Pod is running but gets no traffic?**
Check readiness, then whether the service selector matches the pod labels and has endpoints, then ports, then network policy.

**3. Requests or limits?**
Requests reserve capacity for scheduling. Limits cap use. Too much memory gets the container killed, too much CPU gets it throttled.

**4. Readiness or liveness?**
Readiness removes the pod from traffic. Liveness restarts it. Checking a database in liveness can restart everything during a short database outage.

**5. Deployment or StatefulSet?**
StatefulSet gives stable names, ordered rollout and a disk per pod, as databases need. Everything else is usually a Deployment.

**6. How does a rolling update work, and when does it fail?**
New pods start and must become ready before old ones leave. It fails when readiness lies, or when the old and new versions can't share a database schema.

**7. How do you change a database schema with no downtime?**
Expand, migrate, contract: add the new column, write to both, backfill, switch reads, then remove the old one in a later release.

**8. When would you not use Kubernetes?**
A few services and a small team. Managed containers are cheaper to run and easier to understand.

**9. How do you autoscale an LLM server?**
On queue length or time to first token, not CPU. Keep a warm minimum because loading weights takes minutes, and shed load when full.

**10. Why is round-robin poor for LLM traffic?**
Requests vary greatly in size, and it ignores which server already holds a cached prefix. Use routing that knows about queue and cache.

**11. What is Terraform state, and why does it matter?**
It maps your code to real resources. Losing it means Terraform forgets what it owns. Keep it remote, locked, encrypted and restricted.

**12. Someone changed a resource by hand. Now what?**
`plan` shows the drift. Decide whether to put the change into code or let Terraform revert it. Then remove the access that allowed it.

**13. How does CI reach AWS safely?**
OIDC: GitHub proves its identity and gets short-lived credentials for a role limited to that repo and branch.

**14. IAM role or user?**
Roles give temporary credentials and suit apps and people signing in through SSO. Avoid users with permanent keys.

**15. Public or private subnet?**
A public one has a route to an internet gateway. Databases and app servers sit in private ones behind a load balancer.

**16. What do you do first when a secret is pushed to GitHub?**
Revoke or rotate it. Then check for use, clean the history, and add push protection. Deleting the commit alone isn't enough.

**17. Your cloud bill tripled overnight.**
Look at cost by service and by tag. Usual causes: idle GPUs, NAT or cross-region traffic, logs, or a leaked key mining coins. Stop it, then add budgets and anomaly alerts.

**18. SLI, SLO, SLA?**
The measurement, your internal target, and the contract with penalties. An error budget tells you when to stop shipping and fix reliability.

**19. What is GitOps?**
Git holds the desired state and an agent in the cluster applies it. You get history, review and easy rollback.

**20. Merge or rebase?**
Rebase your own unshared branch for a clean history. Merge shared branches. Never rewrite history others have pulled.

**21. How do you find the commit that broke something?**
`git bisect` with an automated test does a binary search through the history.

**22. Design a deployment for a RAG app on AWS.**
Load balancer → containers in private subnets across two zones → Postgres with pgvector → queue and workers for ingestion → S3 for files → secrets manager → traces and alarms. Terraform for all of it, CI with evals, canary release. Then give the monthly cost and what you'd simplify for a small team.

**23. An agent has permission to roll back deployments. How do you keep it safe?**
Allow one narrow action, cap how often it can act, require approval in production, log everything, and add a stop switch. One engineer described [an agent that triggered 23 rollbacks in 18 hours](https://medium.com/@cihatyldz/five-things-that-will-actually-change-in-ai-engineering-in-2027-73e52ad2d317) before he limited it to three every six hours.

**24. Tell me about an incident.**
Impact, how you noticed, how you stopped it, the cause, and what changed so it won't recur. Use the fault you planted in Project 1 if you have no work example, and say it was a drill.
