# Interview: deep learning, Azure and Databricks, experiments, systems

**1. Your training loss won't go down. What do you do first?**
Try to memorise one small batch. If it can't, there's a bug: labels, loss, learning rate, frozen weights or shapes. If it can, look at data and capacity.

**2. What do `model.eval()` and `inference_mode()` each do?**
`eval()` switches layers such as dropout and batch norm to test behaviour. `inference_mode()` stops tracking gradients, saving memory and time. You usually want both.

**3. DDP or FSDP?**
DDP copies the whole model to each GPU and averages gradients. FSDP also splits the weights. Use DDP until the model doesn't fit.

**4. What does gradient accumulation give you?**
A larger effective batch without more memory: add up gradients over several small batches, then step. Batch norm still sees the small batches.

**5. CNN or vision transformer?**
CNNs assume nearby pixels belong together, so they need less data. Transformers do better with lots of data or good pretraining. In practice, start with a pretrained model of either kind.

**6. What is IoU?**
Overlap area divided by combined area of two boxes or masks. Detection counts a hit when IoU passes a threshold.

**7. Why divide by √d in attention?**
Dot products grow with dimension. Without scaling, softmax becomes nearly one-hot and gradients shrink.

**8. Quantise, distil or prune?**
Quantise first, because it's quick. Distil when you need a much smaller model and have data. Prune when the hardware can use the gaps. Measure on your task each time.

**9. OCR says 95% accuracy. Is that good enough for invoices?**
Accuracy of what? A wrong digit in the total matters more than one in the address. Measure per field, check that totals add up, and send unsure ones to a person.

**10. How would you make a voice agent feel fast?**
Stream every stage, start speaking on the first complete phrase, keep the model close and small, and handle interruption. Measure the gap between turns.

**11. What is a managed identity, and why use it?**
An identity Azure manages for your app. It gets short-lived tokens, so there's no secret to leak or rotate. Then grant it the smallest role.

**12. How do you release a new model safely on Azure ML?**
Deploy it beside the old one on the same online endpoint, send it shadow or a few percent of traffic, watch errors, delay and quality, then raise it. Rolling back means moving the traffic back.

**13. When do provisioned throughput units make sense?**
Steady, high, predictable traffic, or when you need reliable speed. For spiky or low use, pay per token.

**14. Managed or external table?**
Managed: Databricks controls files and optimises them, and dropping the table drops the data. External: files live at a path you control, useful when other systems need them.

**15. Your Spark job has one task running for an hour and 199 finished. Why?**
Skew: one key has most of the rows. Confirm in the Spark UI, then use adaptive execution, broadcast the small side, or salt the key.

**16. Someone deleted rows from a Delta table by mistake. What now?**
Find the version in `DESCRIBE HISTORY` and restore it. It works only if `VACUUM` hasn't removed the old files. Then fix who may delete.

**17. Auto Loader or `COPY INTO`?**
`COPY INTO` suits a modest number of files loaded occasionally. Auto Loader tracks huge numbers of files continuously and handles schema changes.

**18. Terraform or Bicep?**
Bicep is Azure only, needs no state file and supports new features quickly. Terraform covers many providers with one workflow, but you must look after its state. Follow the team.

**19. Your 50/50 test shows 50.8/49.2 with a million users. Problem?**
Yes. By chance you'd expect a difference well under 0.2 points. It's a sample ratio mismatch, so find the bug before reading results.

**20. A city got a new feature without a test. Did it work?**
Compare its change with similar cities (difference in differences), check that they moved together before, and try synthetic control. State what you had to assume.

**21. What's wrong with contacting the customers most likely to churn?**
Some leave whatever you do, and some leave because you contacted them. You want those whose behaviour changes: uplift, learned from past randomised contact.

**22. Daily active users fell 8%. Walk me through it.**
Check that it's real, find the exact start, split new and returning, then by platform, region and version. Look for releases, outages and holidays. Give the likeliest cause and the next check.

**23. Should you control for everything you can measure?**
No. Control for things that cause both treatment and outcome. Controlling for something the treatment caused hides part of the effect or creates a false one.

**24. A payment request timed out. Do you retry?**
Only with an idempotency key, so a repeat returns the first result. Without one, the customer might pay twice.

**25. Explain CAP without jargon.**
When machines can't talk, either answer with possibly old data or refuse to answer. You can't have both until the link returns.

**26. Why did our cache make the outage worse?**
A popular entry expired and thousands of requests hit the database together. Use a lock or early refresh, spread expiry times, and serve slightly old data while refreshing.

**27. A user asks to be deleted. Where do you look?**
Main database, copies, warehouse, search and vector indexes, caches, logs, training sets, backups and outside providers. Test it, and record that it was done.

**28. Your loan model is equally accurate for two groups. Is it fair?**
Not necessarily. One group may be wrongly refused far more often. Compare each error type, choose the measure with the business and legal teams, and write down why.

**29. The LLM bill doubled. What do you check?**
Cost per finished task by feature. Then retries, longer prompts, cache hit rate, a model change and unusual users. Fix the largest cause first.

**30. RPO and RTO?**
How much data you can lose, and how long you can be down. They decide how often you back up and how much standby you pay for.

**31. Streamlit or a proper front end?**
Streamlit for internal tools and early feedback. A real front end when you have many users, custom interaction or tight performance needs.

**32. Explain your last project to our finance head.**
Say what decision it improved, by how much, how sure you are, what it costs, and what you need. No model names unless asked.
