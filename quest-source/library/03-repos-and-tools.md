# Repos and tools worth knowing

I did **not** install, run or security-check these, and couldn't see their last update from here. If a link doesn't open, search the name. Star counts aren't proof of quality.

**Before installing anything:** check the owner, last update, open issues and licence. Skills and plugins can run code with your permissions, so read them first.

## Use these to learn

| Repo | Why |
|---|---|
| [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub) | Many worked RAG, agent and MCP projects |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | Complete LLM apps to read: agents, multi-agent teams, voice, MCP, memory and fine-tuning. Apache-2.0 |
| [anthropics/skills](https://github.com/anthropics/skills) | Official example skills, including `mcp-builder` |
| [microsoft/data-formulator](https://github.com/microsoft/data-formulator) | AI-assisted charts and data shaping. Works with BigQuery, OpenAI, Azure and Ollama. MIT |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) | Classic system design |
| [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) | Computer science study plan. Long, so pick parts |
| [yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook) | Practical interview preparation |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | Legal free books |

## Free courses in a repo

| Repo | Why |
|---|---|
| [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | Free, hands-on MLOps course |
| [DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) | Free data engineering course |
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Build a small GPT and understand it |
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | Free agent lessons |

## Useful once you use Claude Code

| Tool | What it does |
|---|---|
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Agent drives a browser to test your app |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Same job from the command line, said to use fewer tokens |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Engineering skills, such as being questioned on a plan first |
| Get Shit Done (GSD) | Splits work into phases and saves state |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Memory between sessions. Check what it stores |
| Security audit skill | Looks for vulnerabilities. A helper, not a replacement for review |
| CodeRabbit, Greptile | AI code review. Paid for some uses |
| Claude Code Setup plugin | Suggests hooks and skills for your project |

**My advice:** install two or three, not twenty. Every extra tool uses context and adds risk.

## Job search

| Repo | What it does |
|---|---|
| [santifer/career-ops](https://github.com/santifer/career-ops) | Scores jobs against your CV and tailors applications |
| [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search) | Similar framework, run from Claude Code |

Both are worth forking **as portfolio projects**. Read everything they write before you send it.

## Interesting ideas, not priorities

- **Colibrì** (JustVugg): runs a huge mixture-of-experts model by streaming from disk. A great way to understand MoE and memory.
- **fast-anything** (EL4CTEO): finds slow functions, rewrites them in Rust and checks results match. Good for learning profiling.
- **Ruflo** (ruvnet): many parallel agents. Its popular claims ("60 agents", "75% saving") weren't evidenced. Learn one agent well first.
- **OmniRoute, Headroom:** model routing and context compression. Know the ideas. Sending code through many free providers is a privacy risk.
- **Visi:** an animated face for an agent, in React.

## Use with care

- **reverse-api-engineer** (kalil0321): records a site's traffic and writes an API client. [Known risks](https://explainx.ai/blog/reverse-api-engineer-github-trending-website-to-typed-api-client-har-agent-risks-december-2026) include breaking site terms and saving your login cookies in the recording. Use it only on systems you own.
- **Scrapling** (D4Vinci): a capable scraper, but it's often sold for getting past bot protection. Prefer official APIs and open data.
- **Kickbacks extension:** pays you to show adverts while Claude Code thinks. It puts third-party code in your editor. Skip.
- **Trading skills and stock prompts:** fine for learning simulation. Not advice.

## Platforms

- **Free model access for learning:** Google AI Studio, OpenRouter, Groq. Limits change, and free tiers may use your data, so don't send anything private.
- **App stack**: Supabase, Vercel, GitHub, Clerk, Stripe, Resend, PostHog, Sentry, Upstash, Pinecone. For a portfolio, Postgres and one host is plenty.
- **Demos:** Streamlit and **Gradio**. Hugging Face Spaces hosts them.
- **Automation:** n8n (can be self-hosted), Google Opal, Make. Handy, not a core engineering skill.

## Front-end and design (not part of this path)

frontend-design, UI UX Pro Max, Hallmark (Nutlope), Impeccable, Taste, Stitch, Astryx, daisyUI, GSAP, Vanta.js, SwiftPieces, Antialgorithm, Figma and Mobbin MCP. Come back when you're polishing a demo.
