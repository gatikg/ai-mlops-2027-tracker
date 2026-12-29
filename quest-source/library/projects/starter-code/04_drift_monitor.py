"""Churn model done honestly: baseline, leakage trap, business threshold, drift alert."""
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["tenure_months", "monthly_fee", "support_calls", "logins_30d"]


def make_customers(n, seed, shifted=False):
    r = np.random.default_rng(seed)
    d = pd.DataFrame({
        "tenure_months": r.gamma(2.0, 12, n),
        "monthly_fee": r.normal(650 if shifted else 500, 120, n),   # price rise
        "support_calls": r.poisson(2.2 if shifted else 1.2, n),     # more complaints
        "logins_30d": r.poisson(12, n),
    })
    z = (-2.6 - 0.04 * d.tenure_months + 0.004 * (d.monthly_fee - 500)
         + 0.55 * d.support_calls - 0.05 * (d.logins_30d - 12))
    d["churned"] = r.random(n) < 1 / (1 + np.exp(-z))
    # Recorded AFTER a customer leaves, so it must never be a feature.
    d["exit_survey_sent"] = np.where(d.churned, r.random(n) < 0.9, r.random(n) < 0.02).astype(int)
    return d


def psi(expected, actual, bins=10):
    """Population stability index, with bins from the training data."""
    edges = np.unique(np.quantile(expected, np.linspace(0, 1, bins + 1)))
    if len(edges) < 3:
        raise ValueError("too few distinct values for PSI")
    inner = edges[1:-1]
    share = lambda x: np.bincount(np.searchsorted(inner, x, side="right"), minlength=len(inner) + 1) / len(x)
    e, a = np.clip(share(expected), 1e-4, None), np.clip(share(actual), 1e-4, None)
    return float(np.sum((a - e) * np.log(a / e)))


def best_threshold(y, p, offer_cost=100, saved_value=1500, success=0.3):
    """Pick the cut-off that earns the most, assuming offers save 30% of true churners."""
    grid = np.linspace(0.01, 0.9, 90)
    profit = [((p >= t) & y).sum() * success * saved_value - (p >= t).sum() * offer_cost for t in grid]
    i = int(np.argmax(profit))
    return float(grid[i]), float(profit[i])


if __name__ == "__main__":
    data = make_customers(12000, seed=1)
    train, rest = train_test_split(data, test_size=0.4, random_state=0, stratify=data.churned)
    valid, test = train_test_split(rest, test_size=0.5, random_state=0, stratify=rest.churned)
    print(f"churn rate {data.churned.mean():.1%}, so 'nobody churns' is {1 - data.churned.mean():.1%} accurate and useless\n")

    logit = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(train[FEATURES], train.churned)
    boost = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, random_state=0).fit(train[FEATURES], train.churned)
    leaky_cols = FEATURES + ["exit_survey_sent"]
    leaky = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, random_state=0).fit(train[leaky_cols], train.churned)

    print("PR-AUC on test (higher is better, chance = churn rate)")
    models = {"logistic": (logit, FEATURES), "boosting": (boost, FEATURES), "LEAKY boosting": (leaky, leaky_cols)}
    for name, (m, cols) in models.items():
        print(f"  {name:<15}{average_precision_score(test.churned, m.predict_proba(test[cols])[:, 1]):.3f}")
    print("  The leaky score looks great and would vanish in production.\n")

    # Choose the model and the threshold on validation data, report on test.
    name = max(["logistic", "boosting"], key=lambda n: average_precision_score(
        valid.churned, models[n][0].predict_proba(valid[FEATURES])[:, 1]))
    model = models[name][0]
    t, _ = best_threshold(valid.churned.to_numpy(), model.predict_proba(valid[FEATURES])[:, 1])
    flagged = model.predict_proba(test[FEATURES])[:, 1] >= t
    y = test.churned.to_numpy()
    profit = (flagged & y).sum() * 0.3 * 1500 - flagged.sum() * 100
    print(f"chosen: {name}, threshold {t:.2f}. On test: contact {flagged.sum()} of {len(test)}, "
          f"assumed net gain {profit:,.0f}\n")

    for label, batch in [("normal month", make_customers(4000, seed=2)),
                         ("after price rise", make_customers(4000, seed=3, shifted=True))]:
        print(label)
        for f in FEATURES:
            v = psi(train[f].to_numpy(), batch[f].to_numpy())
            print(f"  {f:<15}PSI {v:.3f}  {'ALERT' if v > 0.25 else 'watch' if v > 0.1 else 'ok'}")

# Exercises
# 1. Change the offer cost to 300. What happens to the threshold?
# 2. Make churn depend differently on price without changing the inputs. Does PSI notice? (Concept drift.)
# 3. Save the model with MLflow and write a test that fails if exit_survey_sent is ever used.
