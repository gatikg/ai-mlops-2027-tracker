# Starter code

Five small programs. No API key and no internet needed once the packages are installed.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python 01_rag_eval.py
```

| File | Idea it shows | Grows into |
|---|---|---|
| `01_rag_eval.py` | Compare keyword, vector and hybrid search with numbers | Project 3 |
| `02_agent_loop.py` | An agent loop with validation, approval, retries and limits | Project 4 |
| `03_judge_calibration.py` | Check an automatic grader against human labels | Project 3 |
| `04_drift_monitor.py` | Churn model, a leakage trap and a drift alert | Project 1 |
| `05_mcp_upgrade_check.py` | Find code that the newest MCP spec removed or deprecated | Flagship A |

The data is made up, and the "model" in 02 and the "judge" in 03 are simple stand-ins. Results show the *method*, not real-world performance. Each file ends with exercises.
