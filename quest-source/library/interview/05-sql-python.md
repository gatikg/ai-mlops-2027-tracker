# Interview: SQL and Python

Solve each first. SQL uses PostgreSQL style.

## SQL

**1. Second-highest salary, handling ties and missing values.**
```sql
SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
```

**2. Customers who bought in January and not in February 2026.**
```sql
SELECT DISTINCT customer_id FROM orders o
WHERE order_date >= '2026-01-01' AND order_date < '2026-02-01'
  AND NOT EXISTS (SELECT 1 FROM orders f WHERE f.customer_id = o.customer_id
                  AND f.order_date >= '2026-02-01' AND f.order_date < '2026-03-01');
```

**3. Share of revenue by category.**
```sql
SELECT category, ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER (), 1) AS pct
FROM sales GROUP BY category ORDER BY pct DESC;
```

**4. Month-1 retention by cohort.**
```sql
WITH a AS (SELECT DISTINCT user_id, DATE_TRUNC('month', ts)::date AS m FROM events),
c AS (SELECT user_id, MIN(m) AS cohort FROM a GROUP BY user_id)
SELECT c.cohort, COUNT(*) AS users,
       ROUND(100.0 * COUNT(a.user_id) / COUNT(*), 1) AS m1_pct
FROM c LEFT JOIN a ON a.user_id = c.user_id AND a.m = c.cohort + INTERVAL '1 month'
GROUP BY c.cohort ORDER BY c.cohort;
```

**5. Delete duplicates, keep the lowest id.**
```sql
DELETE FROM users a USING users b WHERE a.email = b.email AND a.id > b.id;
```

**6. Sessions: a new one starts after 30 minutes idle.**
```sql
WITH x AS (SELECT user_id, ts,
  CASE WHEN ts - LAG(ts) OVER (PARTITION BY user_id ORDER BY ts) <= INTERVAL '30 minutes'
       THEN 0 ELSE 1 END AS is_new FROM events)
SELECT user_id, ts, SUM(is_new) OVER (PARTITION BY user_id ORDER BY ts) AS session_no FROM x;
```

**7.** `WHERE` or `HAVING`? *Before grouping, and after.*
**8.** `UNION` or `UNION ALL`? *The first removes duplicates and costs more.*
**9.** When does an index not help? *Small tables, conditions matching most rows, functions on the column, or a leading wildcard.*
**10.** CTE or temp table? *A CTE is for readability in one query. A temp table is reused and can be indexed.*

## Python

**11. List, tuple, set, dict?** Ordered and changeable; ordered and fixed; unique with fast lookup; key to value.
**12. Mutable default argument trap?** `def f(x, items=[])` shares one list between calls. Use `None`.
**13. What is the GIL?** In standard Python only one thread runs Python code at a time. Threads or async help waiting, processes help computing. Free-threaded builds exist, but support varies by library.
**14. Generator: why?** Produces items one at a time, so memory stays flat.
**15. Decorator?** A function that wraps another, used for retries, timing and caching.

**16. Retry with backoff and jitter** *(often asked for AI roles)*
```python
import random, time
def retry(fn, tries=5, base=0.5, cap=20, retry_on=(TimeoutError,)):
    for i in range(tries):
        try:
            return fn()
        except retry_on:
            if i == tries - 1:
                raise
            time.sleep(random.uniform(0, min(cap, base * 2 ** i)))
```

**17. Limit concurrent model calls**
```python
import asyncio
async def run_all(items, worker, limit=8):
    sem = asyncio.Semaphore(limit)
    async def one(x):
        async with sem:
            return await worker(x)
    return await asyncio.gather(*(one(x) for x in items))
```

**18. Cosine similarity, top k**
```python
import numpy as np
def top_k(q, M, k=5):
    q = q / np.linalg.norm(q)
    M = M / np.linalg.norm(M, axis=1, keepdims=True)
    s = M @ q
    return np.argsort(-s)[:k]
```

**19. Chunk text with overlap**
```python
def chunk(words, size=200, overlap=30):
    if not 0 <= overlap < size:
        raise ValueError("overlap must be smaller than size")
    step = size - overlap
    return [words[i:i + size] for i in range(0, max(len(words) - overlap, 1), step)]
```

**20. Token bucket rate limiter**
```python
import time
class Bucket:
    def __init__(self, rate, capacity):
        self.rate, self.cap = rate, capacity
        self.tokens, self.t = capacity, time.monotonic()
    def allow(self, n=1):
        now = time.monotonic()
        self.tokens = min(self.cap, self.tokens + (now - self.t) * self.rate)
        self.t = now
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False
```

**pandas:** know `groupby().agg`, `merge(validate="one_to_many")`, `pivot_table`, `resample`, and why loops over rows are slow.

**Algorithms:** for AI and data roles, cover arrays, hash maps, two pointers, sliding window, binary search, heaps, BFS and DFS, plus simple dynamic programming. About 75 well-understood problems beats 400 rushed ones. Large product companies still go harder.
