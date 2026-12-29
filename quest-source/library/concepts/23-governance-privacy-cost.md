# 23. Responsible AI, governance and cost

Companies ask for this once a project is real. It isn't legal advice. Few applicants can talk about it, so it's cheap leverage.

## Responsible AI

- **Fairness:** compare error rates between groups, not just overall accuracy. Common measures conflict, so you must choose one and say why
- **Proxy variables:** removing gender doesn't help if a postcode or job title stands in for it
- **Explainability:** a reason the affected person can use. SHAP explains the model, not the world
- **Human oversight:** the reviewer needs time, information and the power to say no. Otherwise it's decoration
- **Model card:** purpose, data, results by group, limits, owner. **Data sheet:** the same for a dataset
- **NIST AI Risk Management Framework:** govern, map, measure, manage. **ISO/IEC 42001:** a certifiable management system for AI

## Laws to recognise

| Law | What engineers feel |
|---|---|
| **India's DPDP Act** | Rules were notified in November 2025, with most duties applying after 18 months, so **around mid-May 2027**. Clear notice and consent, purpose limits, deletion, breach reporting, extra care with children |
| **GDPR** (EU) | Legal basis, access and deletion requests, limits on purely automated decisions, transfers outside the EU |
| **EU AI Act** | Duties grow with risk. Stand-alone high-risk systems now due 2 December 2027 |

**What to build because of them:** a list of where personal data goes, deletion that also reaches **indexes, caches, logs and backups**, region choices for **data residency**, retention limits, and an audit trail.

## Data governance

- **Catalogue, lineage, ownership:** what exists, where it came from, who answers for it
- **Data contract:** producer and consumer agree on schema, meaning and freshness, and CI checks it
- **Classification and masking:** tag personal data, then apply access rules by tag
- **Least privilege** for people, pipelines and agents, reviewed regularly

## Cost, or FinOps

1. **See it:** tag everything, and show cost per team and per request
2. **Cut waste:** idle clusters, oversized machines, forgotten disks, logs kept forever
3. **Pay less for what's left:** reserved capacity for steady work, spot machines for work that can restart
4. **For LLMs:** smaller model where quality holds, prompt caching, shorter context, batch API, fewer retries

Report **cost per finished task**. A cheap call that fails and gets redone isn't cheap.

## Disaster recovery

- **RPO:** how much data you can lose. **RTO:** how long you can be down
- A backup you've never restored is a hope. Practise it
- ML extras: can you rebuild the index, and return to last month's model *with* its data and code?
- Plan for your model provider failing or retiring a model. Keep a tested second choice

**Build:** a model card for Project 1, a data-flow map and a deletion test for Project 3, and a cost page for Project 5.
