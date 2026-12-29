# Interview: MLOps, serving and data engineering

**1. Take me from notebook to production.**
Move code to tested modules, pin dependencies, track runs, register the model, containerise, add data and quality gates in CI, deploy as shadow then canary, monitor, and practise rollback.

**2. Data drift or concept drift?**
Inputs change, or the link between inputs and outcome changes. The first can be seen without labels. The second usually needs outcomes.

**3. Drift alert fires. Retrain?**
Investigate first: broken pipeline, season, or real change? Retraining on broken data makes things worse.

**4. Labels take 60 days. How do you monitor?**
Input and prediction distributions, early proxies, a small manually labelled sample, then real quality when labels arrive.

**5. What is training-serving skew?**
Features are computed differently in the two places. Share the code, log live features, and compare.

**6. Batch or real-time?**
Batch unless the decision depends on something that just happened. It's cheaper and easier to fix.

**7. Shadow, canary, blue-green?**
Shadow gets real traffic but doesn't affect users. Canary affects a few. Blue-green switches everyone between two environments.

**8. When do you need a feature store?**
Several models sharing features online and offline. Not for one model.

**9. What does continuous batching solve?**
In static batching, short requests wait for the longest. Continuous batching swaps finished requests for new ones at each step, so the GPU stays busy.

**10. Reduce time to first token.**
Find out whether it's queueing or prefill. Shorten or cache the prompt, add capacity, separate long prompts, or use a smaller model.

**11. Does an 8B-parameter model fit on a 16 GB GPU?**
At 16-bit the weights alone are about 16 GB, so no, not with a KV cache. At 8-bit about 8 GB, yes, with limited context. At 4-bit about 4 to 5 GB, comfortably.

**12. When is self-hosting cheaper?**
When the GPU stays busy. Compare hourly cost ÷ real tokens served with the API price, and include engineers' time.

**13. Explain LoRA.**
Freeze the weights and learn a low-rank update, two small matrices per layer. Much less memory, and adapters can be swapped.

**14. Quality fell after quantising. What next?**
Compare by task, use a better method or calibration data, keep sensitive layers at higher precision, or go from 4-bit to 8-bit.

**15. How do you do CI for an LLM app?**
Unit tests for code, a small eval set on each pull request with a pass margin, the full set nightly, versioned prompts, and a canary.

**16. The provider retires your model in 60 days. Plan?**
Run evals on candidates, adjust prompts, shadow, canary, switch. Easy if you have evals and a gateway.

## Data engineering

**17. Make a pipeline idempotent.**
Write by partition with overwrite or merge on a key, so a re-run replaces instead of duplicating.

**18. Star schema or one big table?**
Star for clarity, reuse and consistent definitions. One wide table can suit a single dashboard.

**19. SCD type 2?**
Add a new row for each change with valid-from, valid-to and current flags, so you can report history as it was.

**20. A Spark job is slow. How do you look at it?**
Open the Spark UI, find the slow stage, and check for skew, large shuffles, spilling, and too many small files. Then broadcast small tables, filter early and fix the partitioning.

**21. Does Kafka guarantee order?**
Only within a partition. Use a key, such as customer id, when order matters.

**22. Exactly-once delivery?**
Hard across systems. Use at-least-once with idempotent writes or deduplication by event id.

**23. The dashboard number is wrong. What do you do?**
Tell people, trace the lineage back, find the first wrong step, fix and backfill, then add the test that would have caught it.

**24. Warehouse bill doubled. Why?**
Find the most expensive queries and what changed: full scans, missing partition filters, frequent refreshes, or oversized compute.
