"""Can you trust an automatic grader? Compare it with human labels first.

judge() is a deliberately weak stand-in: it passes long, confident answers.
Real LLM judges can show the same bias.
"""
import numpy as np
from sklearn.metrics import cohen_kappa_score

# (answer, human label: 1 = good, 0 = bad)
DATA = [
    ("Refunds take 30 days from delivery. You need the original receipt and card.", 1),
    ("Yes, within 30 days.", 1),
    ("Our policy is extremely generous and you can definitely return anything at any time you like.", 0),
    ("I don't know. The documents don't mention student discounts.", 1),
    ("Absolutely, students always receive a guaranteed 50% discount on every single product we sell.", 0),
    ("Express delivery arrives the next day and standard takes 3 to 5 working days.", 1),
    ("Delivery is fast.", 0),
    ("Shipping abroad takes 10 to 15 working days and customs duty may apply.", 1),
    ("International parcels are definitely delivered the next morning, completely free of any duty.", 0),
    ("Gift cards never expire.", 1),
    ("Gift cards expire.", 0),
    ("Use the sign in page, choose forgot password and follow the link in the email.", 1),
    ("Call the bank.", 0),
    ("Electronics are covered for two years against manufacturing faults.", 1),
    ("Everything we sell is certainly covered for life against all possible damage and accidents.", 0),
    ("You can cancel free of charge until the order leaves the warehouse.", 1),
    ("No.", 0),
    ("Data is stored in India and deleted on request within 30 days.", 1),
    ("We definitely never store any customer information of any kind on any system anywhere.", 0),
    ("Send a photo and we ship a replacement at no charge.", 1),
]


def judge(answer):
    return int(len(answer.split()) >= 8)


def rates(human, pred):
    tpr = pred[human == 1].mean()        # good answers it passes
    tnr = (1 - pred[human == 0]).mean()  # bad answers it catches
    return tpr, tnr


def corrected_pass_rate(observed, tpr, tnr):
    """Rogan-Gladen: undo the judge's known error rates. Needs tpr + tnr > 1."""
    if tpr + tnr <= 1:
        return None  # judge is no better than guessing
    return float(np.clip((observed + tnr - 1) / (tpr + tnr - 1), 0, 1))


def bootstrap_ci(values, n=5000, seed=0):
    rng = np.random.default_rng(seed)
    means = rng.choice(values, size=(n, len(values))).mean(axis=1)
    return np.percentile(means, [2.5, 97.5])


if __name__ == "__main__":
    human = np.array([h for _, h in DATA])
    pred = np.array([judge(a) for a, _ in DATA])
    tpr, tnr = rates(human, pred)
    lo, hi = bootstrap_ci((human == pred).astype(float))
    print(f"agreement           {np.mean(human == pred):.2f}  (95% interval {lo:.2f} to {hi:.2f})")
    print(f"Cohen's kappa       {cohen_kappa_score(human, pred):.2f}  (0 = chance, 1 = perfect)")
    print(f"good answers passed {tpr:.2f}")
    print(f"bad answers caught  {tnr:.2f}")
    fixed = corrected_pass_rate(0.80, tpr, tnr)
    print("\nIf this judge reported an 80% pass rate on new answers:")
    print("  corrected estimate:", "none, the judge is no better than guessing" if fixed is None else f"{fixed:.2f}")
    if fixed in (0.0, 1.0):
        print("  (hit the limit, so the error rates don't carry over. Label more answers.)")
    print("\nDisagreements to read:")
    for (a, h), p in zip(DATA, pred):
        if h != p:
            print(f"  human={h} judge={p}  {a}")

# Exercises
# 1. Improve judge() with a rule that catches "definitely", "certainly", "always". Is that cheating? Why?
# 2. Split the data: tune on half, report on the other half.
# 3. Replace judge() with an LLM and a pass/fail rubric. Recheck these numbers.
