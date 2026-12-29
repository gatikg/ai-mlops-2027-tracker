# Project briefs

These are the detailed briefs behind the seven projects in [the plan](../PLAN-30-SEP-2027.md). Your level page tells you what to build. Come here for the how.

| Your plan | Brief to use | Why it's there |
|---|---|---|
| **Project 1.** Self-watching forecast service | **I**, then **E** | Data science, ML and MLOps in one |
| **Project 2.** Lakehouse with a decision on top | **J**, with the page from **G** | Data engineering and analytics |
| **Project 3.** Evaluated document system | **B**, then **D** | The most common AI feature, properly tested |
| **Project 4.** Operations agent through MCP | **C** | Agents that act safely |
| **Project 5.** Guarded multi-agent platform | **K** | Running AI in production |
| **Project 6.** Small model that beats a big one | **F** | Tuning, serving and cost |
| **Project 7.** MCP upgrade checker | [Flagship A](TOUGH-AND-FLAGSHIP.md) | Open source for other people |

**Applying for analyst or data scientist roles?** Add **H**, the experiment analysis. It takes a weekend or two.

## A project is finished when

- [ ] Someone else can run it with one command
- [ ] There's a baseline and a measured improvement
- [ ] You tested what happens when things fail
- [ ] You know the cost per request or per run
- [ ] The README opens with the result, a picture and a diagram
- [ ] There's a section called "What didn't work"
- [ ] You can explain every line, including those AI wrote

**On résumé lines below:** X means *your own measured number*. Never fill it with a guess.

---

## A. Churn model done honestly
**Level:** starter · **Stack:** pandas, scikit-learn, LightGBM, FastAPI, Docker

Predict who will leave, and decide who is worth contacting.
1. Set a cutoff date. Features come from before it, the outcome from after
2. Baseline rule, logistic regression, then boosting
3. Choose the threshold from offer cost and customer value
4. Check calibration and results for each segment
5. Serve it, with tests that block leaky columns

**Measure:** PR-AUC against baseline, lift in the top 10%, expected gain.
**Stand out:** explain why "most likely to leave" isn't the same as "most worth contacting".
**Start from:** `starter-code/04_drift_monitor.py`
**Résumé:** *Built a churn model that found X% of leavers in the top 10% of scores, X times the baseline, with a threshold set by contact cost.*

## B. Document Q&A with citations
**Level:** core · **Stack:** FastAPI, Postgres + pgvector, a reranker, any LLM API

Choose awkward documents people care about: GST circulars, insurance policies, university rules. Avoid "chat with my PDF".
1. Parse with headings and tables kept
2. Compare keyword, vector, hybrid, and hybrid with reranking
3. Every claim cites its passage, and it refuses when evidence is missing
4. Two users with different permissions
5. Update and delete documents properly

**Measure:** recall@5 for each setup, faithfulness, correct refusals, p95 delay, cost per question, on 50 or more questions.
**Stand out:** publish the comparison table and your ten worst failures.
**Start from:** `starter-code/01_rag_eval.py`
**Résumé:** *Raised retrieval recall@5 from X to X on a 50-question test set by adding hybrid search and reranking, at X per question.*

## C. Agent with approvals, plus an MCP server
**Level:** core · **Stack:** Python, Postgres, MCP Python SDK, LangGraph or plain code

An operations agent for a small shop: look up orders, draft replies, propose refunds.
1. Write the loop yourself first
2. Expose three read-only tools through MCP
3. Writes need approval above a limit, and are safe to repeat
4. State is saved, so approval can come an hour later
5. Attack it with instructions hidden in order notes

**Measure:** final-state success over five runs per task, attack success before and after, cost per completed task.
**Start from:** `starter-code/02_agent_loop.py`
**Résumé:** *Built a support agent that completed X% of 40 test tasks on every one of 5 runs, and cut prompt-injection success from X% to X%.*

## D. Eval platform for LLM apps
**Level:** strong · **Stack:** Python, SQLite or Postgres, Streamlit, GitHub Actions

Few candidates have this, which is why it stands out.
1. Test sets with versions, run against several prompts or models
2. Code checks first, then an LLM judge
3. Compare the judge with your own 100 labels
4. Show case-by-case changes, not only averages
5. A pull request fails when quality drops

**Measure:** judge agreement, regressions caught (plant ten), run cost.
**Start from:** `starter-code/03_judge_calibration.py`
**Résumé:** *Built an eval pipeline that caught X of 10 planted regressions before release, with a judge matching human labels X% of the time.*

## E. Automated ML pipeline with drift alerts
**Level:** core for MLOps · **Stack:** MLflow, Prefect or Airflow, Docker, GitHub Actions, one cloud, Evidently

Take your forecast to production, on Azure.
1. Scheduled: check data → train → evaluate → register → deploy
2. A new model must beat the current one, and on key segments too
3. Canary, then full release, with one-command rollback
4. Drift and quality dashboard
5. Write a short incident report about a failure you caused on purpose

**Measure:** time from commit to deploy, time to detect a planted fault, time to roll back.
**Résumé:** *Automated training and release with quality gates. Detected planted data faults in X minutes and rolled back in X.*

## F. Serve and fine-tune a small open model
**Level:** advanced · **Stack:** Hugging Face, PEFT, vLLM, a rented GPU

One narrow job, such as turning messy product text into a fixed schema.
1. Baseline: large model through an API, and small model with prompting only
2. QLoRA on 500 to 2,000 checked examples, with no overlap with the test set
3. Serve with vLLM and load test
4. Compare full, 8-bit and 4-bit
5. Work out the traffic level where self-hosting becomes cheaper

**Measure:** field accuracy, TTFT, tokens per second, cost per 1,000 requests.
**Watch:** GPU rental runs by the hour. Set a budget alert and shut it down. Check the model's licence.
**Résumé:** *Fine-tuned a small model to X% field accuracy, against X% for a large model, at X% of the cost per request.*

## G. Analytics case that ends in a decision
**Level:** starter · **Stack:** SQL, Power BI or Tableau, a little Python

Pick local data: Bengaluru rents, air quality, metro ridership, food prices.
Work in this order: problem, audience, metric, data, cleaning, analysis, findings, recommendation, follow-up.
**Deliver:** one dashboard page, a two-minute video, and a one-page memo with one recommendation.
**Measure:** size of the opportunity with a range, not a single figure.
**Résumé:** *Analysed X records and found that X accounts for X% of the problem. Recommended X, worth an estimated X to X.*

## H. Experiment analysis
**Level:** core for data science · **Stack:** Python, SQL, statsmodels

Use an open A/B test dataset, or simulate one *and say so*.
1. Power calculation first
2. Check the split
3. Effect with interval, guardrails, a few segments chosen beforehand
4. Reduce noise with CUPED
5. Show by simulation how peeking raises false alarms

**Measure:** interval width before and after CUPED, false-alarm rate with and without peeking.
**Résumé:** *Analysed an experiment of X users. CUPED narrowed the interval by X%, giving a clear decision.*

## I. Demand forecast that beats the obvious
**Level:** core for data science · **Stack:** pandas, LightGBM, Prophet

1. Baseline: same day last week
2. Statistical model, then boosting with lags and holidays (Diwali matters)
3. Test by rolling forward in time
4. Turn the forecast into a stock decision with costs for too much and too little

**Measure:** error against baseline, interval coverage, money saved.
**Résumé:** *Cut forecast error X% below a seasonal baseline across X products, saving an estimated X in stock costs.*

## J. Data platform with quality checks
**Level:** core for data engineering · **Stack:** Airflow or Dagster, dbt, DuckDB → BigQuery or Databricks, Kafka if justified

Use live public data, such as weather, transit or earthquakes.
1. Raw → cleaned → business layers
2. Incremental loads that can be re-run safely
3. Keep history for one dimension (SCD type 2)
4. Tests that stop bad data, plus a freshness alert
5. Backfill a month, and write down the cost

**Measure:** freshness, test coverage, cost per run, recovery time after a planted failure.
**Résumé:** *Built a pipeline processing X rows a day, X minutes fresh, with X quality checks, for X a month.*

## K. LLM gateway
**Level:** advanced · **Stack:** FastAPI, Redis, Postgres, Grafana

One endpoint in front of several models: routing, fallback, budgets per team, caching, traces.
**Test:** switch a provider off during a load test. Try to make the cache give one user another user's answer, then fix it.
**Measure:** cost saved at equal quality, availability during the outage, added delay.
**Résumé:** *Built an LLM gateway that cut cost X% with no measured quality loss, and kept X% of requests working through a provider outage.*

## L. Something you'd use yourself
**Level:** capstone

Joins several skills around a real problem. Ideas:
- **Your own saved-posts library:** import what you've saved online, extract topics, and search them
- **Job match assistant:** scores roles against your CV with reasons. *You* press send. Study [career-ops](https://github.com/santifer/career-ops) first
- **Show recommender:** a fun embeddings project with a cold-start story
- **Exoplanet detection:** NASA data with very few positives, a good lesson in uneven classes

**Measure:** ten real users for two weeks, how many came back, and what you changed because of them.

---

## Smaller warm-ups

- **SQL:** expense tracker with receipt reading, travel itinerary, Chicago crash analysis, scheduler, book ratings
- **Python:** URL shortener, file organiser, price tracker (where the site allows it)
- **Common datasets:** Airbnb, Spotify, Walmart, Netflix, LinkedIn jobs. Fine for practice, overused in portfolios

## README template

```
# Name: one line on what it does and the main result
Picture or 30-second clip
## Results        table: baseline against yours, with test size
## How it works   one diagram
## Run it         one command
## Decisions      three choices, and what you rejected
## What didn't work
## Limits and next steps
```
