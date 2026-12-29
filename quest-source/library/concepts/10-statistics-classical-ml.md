# 10. Statistics, classical ML and deep learning

Interviews for data science and ML roles still lean on it heavily.

## Statistics

- **Mean, median, spread:** use the median when there are outliers, as with salaries.
- **Standard deviation and standard error:** SD describes the data. Standard error (SD ÷ √n) describes how sure you are of the mean.
- **Central limit theorem:** averages of many independent samples look roughly normal, even if the data doesn't (given finite variance).
- **Confidence interval (95%):** if you repeated the study many times, about 95% of such intervals would contain the true value.
- **p-value:** the chance of data at least this extreme *if there were no effect*. It is **not** the chance that the null is true.
- **Type I error:** false alarm. **Type II:** missed effect. **Power:** chance of catching a real effect, usually set at 80%.
- **Bayes' theorem:** update a belief with evidence. Example: a test that is 99% sensitive and 95% specific for a disease 1 in 1,000 people have gives a positive that is right only about **2%** of the time.
- **Correlation isn't causation.** A **confounder** drives both. **Simpson's paradox:** a trend flips when groups are combined.
- **Multiple testing:** test 20 things at 5% and expect one false alarm. Correct with Bonferroni or Benjamini-Hochberg.

## A/B testing

1. State the hypothesis, **one** primary metric and guardrail metrics
2. Calculate sample size from the baseline, smallest effect worth having, significance and power
3. Randomise by user, and check the split (**sample ratio mismatch** signals a bug)
4. Run for full weeks. **Don't stop early** because it looks good
5. Report the effect with its interval, then decide

**CUPED** uses pre-experiment data to reduce noise. When you can't randomise: difference-in-differences, matching, or regression discontinuity.

## The ML workflow

Define the decision → build a baseline → split data → features → train → validate → error analysis → ship → monitor.

- **Bias and variance:** too simple misses the pattern (underfits). Too flexible memorises noise (overfits).
- **Split properly:** random for independent rows, **by time** for forecasting, **by group** when one customer has many rows.
- **Leakage:** training on information you won't have at prediction time. If the result looks too good, look here first. Fit scalers and encoders on training data only, using a pipeline.
- **Cross-validation:** average over several splits for a steadier estimate.
- **Regularisation:** L1 pushes some weights to exactly zero. L2 shrinks all of them.

## Models

| Model | In a sentence | Use when |
|---|---|---|
| Linear, logistic regression | Weighted sum of features | Baseline, or you must explain it |
| Decision tree | Series of yes/no questions | Very simple rules |
| Random forest | Many trees on random samples, averaged | Strong default |
| **Gradient boosting** (XGBoost, LightGBM, CatBoost) | Each tree fixes the last one's errors | **Usually best on tables** |
| k-means | Groups points around centres | Segments. Scale first |
| PCA | Fewer dimensions, most variance kept | Compression, plots |
| Isolation forest | Isolates odd points quickly | Anomaly detection |

**Bagging** cuts variance (forests). **Boosting** cuts bias (gradient boosting).

## Metrics

- **Precision:** of those flagged, how many were right? **Recall:** of the real ones, how many were found? **F1:** their harmonic mean.
- **Accuracy misleads** when classes are uneven. If 1% is fraud, "never fraud" scores 99%.
- **ROC-AUC:** how well it ranks. **PR-AUC:** better with rare positives.
- **Calibration:** do cases given 70% happen about 70% of the time? Vital when you multiply a probability by money.
- **Threshold:** choose it from the *cost* of each error. 0.5 is just a default.
- **Regression:** MAE is easy to explain, RMSE punishes big errors, MAPE breaks near zero.
- **Imbalance:** try class weights and threshold tuning before SMOTE. Never resample the test set.
- **Explaining:** permutation importance and SHAP describe the *model*, not cause and effect.

## Time series

Trend, seasonality, holidays. **Always beat the naive forecast** ("same as last week"). Validate by rolling forward in time. Tools: ARIMA, Prophet, boosting with lag features.

## Recommenders

**Collaborative filtering** (people like you), **content-based** (items like this), **two-tower** retrieval followed by a ranker at scale. **Cold start:** use popularity and attributes for newcomers.

## Deep learning

- **Training step:** forward → loss → **backpropagation** (chain rule) → optimiser update
- **Optimisers:** SGD with momentum, **AdamW** as the default. **Learning rate** is the most important setting. Warm up, then decay.
- **Vanishing gradients:** fixed with ReLU-type activations, residual connections and normalisation
- **Batch norm** normalises across the batch, **layer norm** across features. Transformers use layer-type norms
- **Dropout, weight decay, early stopping, augmentation:** against overfitting
- **CNN** for images, **RNN/LSTM** for older sequence work, **transformers** for most things now, **diffusion** for images
- **Transfer learning:** start from a trained model. Nearly always right.

**First debugging trick:** make the model overfit one small batch. If it can't, there's a bug.

**Other project ideas:** photo colouring, mood-based music, meeting summaries, handwritten equation solver, exoplanet detection. The exoplanet one is the most distinctive because its data is so imbalanced. Avoid emotion-from-face: the science is weak and the EU restricts some uses.
