# 8. Evals and observability

**The most valuable page here.** Evals are what separates a demo from a product.

## The loop

1. Collect 20 to 50 real or realistic cases. This is your **golden dataset**.
2. Run the system and **read the outputs yourself**.
3. **Error analysis:** write a note on each failure, group the notes, count the groups.
4. Fix the biggest group.
5. Add those cases to the set. Repeat.

Teams often jump to dashboards and skip step 2. Reading 50 outputs teaches more than any metric.

## Kinds of check, cheapest first

- **Deterministic:** valid JSON, contains the id, under 100 words, SQL runs, tests pass. Use as many as you can.
- **Reference-based:** compare with a known answer.
- **LLM-as-judge:** a model grades against a rubric. For tone, faithfulness and helpfulness.
- **Human:** slow, costly, and the standard you calibrate the others against.

## LLM-as-judge without fooling yourself

- **Biases:** prefers the first answer (position), longer answers (verbosity) and its own style (self-preference).
- Prefer **pass/fail on one narrow question** to a 1-to-10 score.
- **Pairwise comparison:** which is better, A or B? Run both orders.
- **Calibrate:** label about 50 to 100 cases yourself. Measure how often the judge catches real failures *and* how often it passes real successes. Plain agreement misleads when most cases pass.
- **Inter-annotator agreement (Cohen's kappa):** if two people don't agree, fix the rubric first.

## Is the difference real?

- 42/50 against 45/50 is probably noise. Use confidence intervals.
- Compare the **same cases** in both versions (a paired test, such as McNemar's).
- Outputs vary, so run each case several times.
- Keep a **held-out set** you don't tune against.

## Agent evals

- **Outcome:** did the end state become right? Check the database, not the agent's claim.
- **Trajectory:** were the steps sensible, permitted and efficient? Don't demand one exact path.
- **Tool-call accuracy**, steps, cost, time, and **pass^k** over repeated runs
- **Simulated users** for multi-turn chats
- Reset the environment between runs

## In the pipeline

- **Offline:** before release. Small set on every pull request, full set nightly.
- **Regression gate:** fail the build if the score drops past a margin.
- **Online:** sample live traffic, watch thumbs, edits, retries and escalations.
- **Canary and shadow:** give 5% of users the new version, or run it silently beside the old one.
- **A/B test:** measure the business result, not just the score.

## Observability

- **Trace:** one request from start to end. **Span:** one step in it, such as retrieval, model call or tool.
- Log the model, prompt version, tokens, cost, delay, retrieved ids and tool arguments.
- **OpenTelemetry** is the open standard. It keeps you free to change vendors.
- **Remove personal data before it's stored.** Traces often hold the most sensitive text you have.
- **Alert on** error rate, p95 delay, cost per request, refusal rate and eval score.
- **Drift:** inputs change, or the provider changes the model. Pin model versions and re-run evals.

**Tools:** Ragas (RAG metrics), DeepEval (pytest-style), promptfoo (prompt comparison and red teaming), Arize Phoenix (tracing), MLflow (experiments). Pick one tracer and one runner.

**Run** `projects/starter-code/03_judge_calibration.py`.
