# 21. Experiments, cause and effect, and product sense

Data scientist posts ask for this more than for deep learning. Basic A/B testing is in the [statistics page](10-statistics-classical-ml.md).

## Choosing a metric

- **North star:** the one number that reflects value to users, such as weekly orders delivered on time
- **Input metrics:** what your team can move. **Guardrails:** what must not get worse, such as refunds or delay
- A good metric is hard to game, moves within weeks, and leads to a decision
- **Funnel, retention, cohort:** where people drop, whether they return, and whether newer groups behave better

## "Orders fell 10% this week. Why?"

1. Is it real? Tracking bug, late data, changed definition
2. When exactly did it start? Compare with the same week last year, holidays included
3. Split it: visitors × conversion × orders each. Which part moved?
4. Cut by city, device, app version, new or returning
5. List what changed inside and outside the company
6. Say what you'd check next, and what you'd do meanwhile

## Beyond the simple A/B test

- **Sample ratio mismatch:** you planned 50/50 and got 50.8/49.2 on a million users. Something is broken, so don't read the result
- **CUPED:** uses each user's earlier behaviour to cut noise, so tests need fewer users
- **Interference:** when users affect each other, as in marketplaces, randomise by city or by time slot (**switchback**)
- **Novelty effect:** early excitement fades. Look at the effect by day since first exposure
- **Sequential tests:** designed so you may look early without inflating false alarms
- **Ratio metrics:** if you randomise users but measure per click, use the delta method or bootstrap by user
- **Bandits:** shift traffic to winners while learning. Good for many short-lived options, poor for a clean estimate

## When you can't randomise

| Method | Idea | It breaks if |
|---|---|---|
| **Difference in differences** | Compare changes, not levels | The groups would have drifted apart anyway |
| **Matching, propensity scores** | Compare similar people | Something important wasn't measured |
| **Regression discontinuity** | Compare just above and below a cut-off | People can nudge themselves over the line |
| **Instrumental variable** | Something that affects the outcome only through the treatment | That "only" isn't true |
| **Synthetic control** | Build a fake twin from other regions | No mix of regions matches the past |

Draw the causes as arrows first (a **DAG**). Control for **confounders**, which cause both. Don't control for things that happen *after* the treatment.

## Uplift

A churn model finds who will leave. **Uplift** finds who will stay *because* you contacted them. Some leave anyway, and some leave because you reminded them. You need past randomised data. Measure with a Qini curve.

## Turning analysis into a decision

Start with the recommendation, then the size of the effect with its range, then how sure you are, then what would change your mind. One chart per point.

**Build:** Project 8. Simulate an experiment, plant a sample ratio bug, and catch it.
