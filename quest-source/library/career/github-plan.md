# GitHub plan: active, credible, and a real shot at going big

## The honest maths on 10,000 forks

- Across 2,001 open-source AI projects above 5,000 stars, the [middle one had 0.115 forks per star](https://olud.ai/blog/fork-to-star-ratio-2026/) (September 2026). At that rate, **10,000 forks means about 87,000 stars**.
- **Courses and exercise repos are the exception.** The most-forked of them come close to one fork per star, because forking is how people take part.
- OpenClaw reached [about 36,000 forks in weeks](https://www.roborhythms.com/openclaw-changed-the-ai-industry/). Its maker had sold a company, had 13 years of experience, and had 43 failed projects just before it. It also had serious security problems.

So nobody can plan for 10,000. What you *can* do is choose a format that gets forked, launch at the right moment, and take several shots.

| Result by 30 September *(my judgement, not data)* | Meaning |
|---|---|
| 10 strangers use it, 3 open issues | Success. Better than most portfolios |
| 100 to 500 stars | Very good. Mention it in interviews |
| 1,000+ stars | Excellent. Recruiters may contact you |
| 10,000+ forks | Rare luck on top of good work |

## Your two shots

**Flagship A: MCP upgrade checker** *(version 0.1 in June, launch in early September, before MCP's autumn release)*
Tells people what in their MCP server breaks or is deprecated, and how to fix it. It has a deadline, a clear audience and a one-line install. A starter is in `projects/starter-code/05_mcp_upgrade_check.py`.

**Flagship B: "Production AI labs"** *(a boss project, any time after level 7)*
20 short, hands-on labs. **You fork the repo, solve a lab, and automated tests grade your fork.** Forking is the way in, so this format gives you your best chance at a high fork count. Your study notes and small builds become the labs.

Full briefs: [tough and flagship projects](../projects/TOUGH-AND-FLAGSHIP.md).

## Before you launch

- [ ] Search GitHub for the same idea. If a good one exists, contribute there instead
- [ ] It works in under two minutes on a clean Windows, Mac and Linux machine
- [ ] The README starts with a short clip, one sentence and one command
- [ ] Licence (MIT or Apache-2.0), contributing guide, issue templates
- [ ] Ten issues labelled "good first issue", each clearly explained
- [ ] CI, tests, a tagged release and a changelog
- [ ] Five people tried it, and you fixed where they got stuck

## Launch week

1. **Tuesday to Thursday:** post to Hacker News (Show HN), relevant subreddits and Discords, following each one's rules on self-promotion
2. Write one useful article about the *problem*, with your tool as one part
3. Reply to every issue within a day
4. Ship a fix release within 48 hours
5. Offer it to newsletters and "awesome" lists where it truly fits
6. Launch again with each major version. One launch is rarely enough

**Never:** buy stars, swap stars, or run fake accounts. It breaks GitHub's rules, it's easy to spot, and it can cost you the account and the job.

## Being "crazy active" without looking fake

Reviewers [treat automated commits, tutorial repos and vague messages as warning signs](https://blog.codercops.com/blog/github-profile-as-hiring-signal-2026). Aim for steady and real:

- **3 to 4 days a week** with a commit that does something
- Messages that say why: `fix: stop retrying on 403, it hid permission errors`
- Work through issues and pull requests, even alone, so your reasoning shows
- Private or missing days are fine. A perfect green graph isn't a goal

## Contributing to projects that matter

This is the surest route to credibility. Choose **two** and stay with them.

| If you like | Look at |
|---|---|
| LLM serving | vLLM, SGLang, llm-d, llama.cpp |
| Agents and protocols | MCP SDKs and docs, LangGraph, LiteLLM |
| MLOps | MLflow, KServe, Evidently |
| Observability | OpenTelemetry's generative AI conventions |
| Practice first | first-contributions |

**The ladder**
1. **Levels 1 to 3:** set it up locally and fix whatever confused you in the docs
2. **Level 4:** reproduce three open bugs and post clear steps
3. **Levels 5 to 9:** fix small bugs, with tests
4. **Level 10 onwards:** own one area, review others' work, take a real feature

**Rules on AI help:** many projects now restrict or ban AI-written pull requests, and since June 2026 [GitHub lets maintainers cap open pull requests](https://gigazine.net/gsc_news/en/20260618-github-limit-pull-request) from outsiders. Read the contributing guide, say when you used AI, and never send code you can't explain. One or two open at a time.

## Profile

- A short README: who you are, two best projects with a number each, how to reach you
- Pin: flagship, eval platform, MLOps pipeline, RAG, one tough project, one outside contribution
- Archive unfinished experiments
- **Safety:** turn on two-factor login and push protection, and never commit keys. If one leaks, revoke it first and clean up later

## Monthly numbers to track

Merged pull requests, issues answered, real users, releases, articles. Stars come last.
