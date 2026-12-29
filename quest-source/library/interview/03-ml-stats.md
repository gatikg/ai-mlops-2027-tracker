# Interview: statistics, ML and deep learning

**1. Explain a p-value to a manager.**
"If the change did nothing, we'd see a result this large only 3% of the time." It isn't the chance that we're right.

**2. The A/B test has p = 0.04 on day 3 of 14. Stop?**
No. Checking repeatedly raises false alarms. Finish the planned run, or use a sequential design chosen beforehand.

**3. Significant, but only +0.1%. Ship?**
Significant isn't the same as important. Compare the interval with the smallest gain worth the cost.

**4. Conversion rose overall but fell on both mobile and desktop. How?**
Simpson's paradox. The mix shifted towards the better-converting device. Look within segments, and ask why the mix changed.

**5. Bias-variance trade-off?**
Simple models miss patterns, flexible ones chase noise. Training and validation error both high means bias. A big gap means variance.

**6. How do you find leakage?**
Suspiciously high scores, one dominant feature, or a feature created after the outcome. Ask of each: "would I have this at prediction time?" Fit preprocessing inside the pipeline.

**7. Fraud is 0.5% of cases. Which metric?**
PR-AUC to compare models, then precision and recall at a threshold set by the cost of errors and how many cases reviewers can handle.

**8. Precision or recall?**
Recall when missing is costly, as in cancer screening. Precision when false alarms are costly, as when blocking payments.

**9. Random forest or gradient boosting?**
Forests average independent trees, lower variance and need little tuning. Boosting builds trees in sequence to correct errors. It's usually more accurate and easier to overfit.

**10. Why does boosting often beat deep learning on tables?**
Tables have mixed, irregular features and modest size. Trees handle that naturally. Deep learning needs structure, such as images or text, or a lot of data.

**11. L1 or L2?**
L1 gives exact zeros, so it selects features. L2 shrinks smoothly and copes better with correlated features.

**12. What is calibration, and when does it matter?**
Predicted 30% should happen 30% of the time. It matters when probabilities drive decisions, like expected loss. Check a reliability curve, and fix with isotonic or Platt scaling.

**13. How do you handle missing data?**
Ask why it's missing. Impute inside the pipeline, add a "was missing" flag, or use a model that handles it. Dropping rows can bias the sample.

**14. High-cardinality categories?**
Target encoding done within folds, hashing, embeddings, or CatBoost. One-hot explodes.

**15. How do you validate a forecast?**
Roll forward through time, and always compare with a naive forecast.

**16. How do you choose k in k-means?**
Elbow and silhouette as hints, but mostly whether the groups are stable and useful. Scale the features first.

**17. Explain backpropagation.**
Compute the loss, then use the chain rule backwards to find how each weight affected it, and step against that direction.

**18. Loss is NaN. What do you check?**
Learning rate too high, log or division by zero, bad inputs, exploding gradients, mixed-precision overflow. Then clip gradients and lower the rate.

**19. Training loss falls, validation loss rises?**
Overfitting. More or augmented data, regularisation, early stopping, a smaller model. Also check the split.

**20. Batch norm or layer norm?**
Batch norm depends on batch statistics, which is awkward with small batches and variable lengths. Layer norm works within each example, so it suits transformers.

**21. Model is good offline and poor in production. Why?**
Training-serving skew, leakage, drift, a different population, delay, or the offline metric doesn't match the goal. Compare logged live features with training features first.

**22. SHAP says income is the top feature. Does raising income reduce churn?**
Not shown. SHAP explains the model, not the world. That needs an experiment or causal design.

**23. When wouldn't you use ML?**
When a rule works, there's little data, errors aren't acceptable, or nobody will act on the output.

**24. Test is 99% sensitive, 95% specific, prevalence 1 in 1,000. Chance of disease if positive?**
Of 100,000 people: 99 true positives and about 4,995 false ones. 99 ÷ 5,094 ≈ **1.9%**.

**25. Two dice: probability of a sum of at least 10?**
6 of 36 outcomes = **1/6**.

**26. Design a churn model.**
Define churn and the decision, such as who gets an offer. Set a cutoff date so features come only from before it. Baseline, then boosting. Measure lift among the customers you can contact, then test whether the *offer* works. The best targets are people the offer changes, not simply those most at risk.
