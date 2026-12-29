# 13. SQL, analytics and BI

## SQL: the patterns that cover most interviews

**Logical order:** FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT. That's why you can't usually use a SELECT alias in WHERE.

```sql
-- 1. Top N per group
SELECT * FROM (
  SELECT e.*, DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r
  FROM employees e
) t WHERE r = 2;

-- 2. Keep the latest row per customer
SELECT * FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
  FROM customers
) t WHERE rn = 1;

-- 3. Month-on-month growth
WITH m AS (
  SELECT DATE_TRUNC('month', order_date) AS mth, SUM(amount) AS rev
  FROM orders GROUP BY 1
)
SELECT mth, rev,
       ROUND(100.0 * (rev - LAG(rev) OVER (ORDER BY mth))
             / NULLIF(LAG(rev) OVER (ORDER BY mth), 0), 1) AS growth_pct
FROM m;

-- 4. Seven-row moving average (one row per day assumed)
SELECT day, AVG(sales) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)
FROM daily_sales;

-- 5. Customers with no orders
SELECT c.* FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);

-- 6. Streaks of consecutive login days (gaps and islands, PostgreSQL)
WITH d AS (SELECT DISTINCT user_id, login_date::date AS day FROM logins),
g AS (SELECT user_id, day,
        day - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day))::int AS grp FROM d)
SELECT user_id, MIN(day) AS start_day, COUNT(*) AS days FROM g GROUP BY user_id, grp;
```

**Traps**
- `NOT IN` with a NULL in the list returns nothing. Use `NOT EXISTS`
- Joining two one-to-many tables multiplies rows and inflates sums. Aggregate first
- A condition on the right table in `WHERE` turns a LEFT JOIN into an inner one. Put it in `ON`
- `COUNT(*)` counts rows, `COUNT(col)` skips NULLs
- `RANK` leaves gaps after ties, `DENSE_RANK` doesn't, `ROW_NUMBER` never ties

**Faster queries:** read the plan, index what you filter and join on, select fewer columns, avoid functions on indexed columns, partition big tables.

## Analysis that leads to action

1. What **decision** will this change?
2. Define the metric exactly (what's an "active" user?)
3. Check the data before trusting it
4. Break the change down: by segment, by new and returning, by step
5. Separate **what happened** from **why you think so**
6. Recommend, with the size of the effect and your confidence

**"Sales fell 10%: why?"** Check that the data is complete → is it seasonal → traffic × conversion × order value → which segment → what changed that week → test the explanation.

**Useful frames:** funnel, cohort retention, RFM, Pareto, unit economics (LTV and CAC).

## Excel

`XLOOKUP`, `INDEX/MATCH`, `SUMIFS`, `FILTER`, `UNIQUE`, PivotTables, Power Query. Still tested for analyst jobs.

## Power BI and Tableau

- **Star schema:** one fact table of events, surrounded by dimension tables. Better than one giant table.
- **Measure or calculated column:** a measure is worked out for the current filters. A column is stored per row. Prefer measures.
- **DAX `CALCULATE`** changes the filters around a calculation. Learn this and most of DAX follows.
- **Row-level security** limits what each viewer sees.
- **Tableau LOD:** `{FIXED [Customer]: SUM([Sales])}` calculates at its own level.

**Charts:** bars for comparison, lines for time, scatter for relationships. Avoid pies with many slices. Write the finding as the title: "Repeat buyers drive 62% of revenue".

## AI in analytics

AI dashboards and Microsoft's open-source **Data Formulator** are useful for speed. Employers still want PL-300-type skills, governance and someone who can check the answer. Always confirm AI-written SQL against a total you know.

## Better project data than Titanic

[Google Dataset Search](https://datasetsearch.research.google.com/), [data.gov](https://data.gov/), [AWS Open Data](https://registry.opendata.aws/), [NASA](https://data.nasa.gov/), [WHO](https://apps.who.int/gho/data/node.home), plus India's data.gov.in (added). One of your creators makes a fair point: interviewers have seen the common Kaggle sets hundreds of times. Local data and a real question stand out.
