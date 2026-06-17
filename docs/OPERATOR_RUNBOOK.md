# Operator Runbook

Quick reference for running a quality check. Full details in [02 — Workflow](02_WORKFLOW.md).

---

## Prerequisites

- Python 3.10+
- Repo cloned locally
- Virtual environment activated

---

## Setup (once per machine)

```powershell
cd quality-intelligence-layer
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python scripts/create_sample_db.py
```

Verify: `data/db_snapshots/sample_enterprise.sqlite` exists.

---

## Every batch run

### Pre-flight checklist

- [ ] Frozen DB snapshot in `data/db_snapshots/`
- [ ] Input files in `data/raw/` (5 CSVs) OR `data/import/batch_import.csv` ingested
- [ ] Every `task_id` linked across files
- [ ] Gold SQL tested manually on snapshot
- [ ] `batch_id` consistent across all tasks

### Run

```powershell
.\.venv\Scripts\activate
python run_quality_check.py
```

Optional dashboard:

```powershell
python -m streamlit run app/streamlit_app.py
```

### Read outputs (in order)

1. `data/processed/batch_score.json`
2. `data/processed/rework_queue.csv`
3. `data/processed/sql_scores.csv`
4. `reports/output/B001_quality_report.md`

---

## Delivery decisions

| Decision | Action |
|----------|--------|
| DELIVER | Ship batch + report |
| DELIVER_WITH_CAVEATS | Ship with documented limits |
| REWORK | Fix rework queue, re-run |
| REJECT_BATCH | Stop — fix gold or batch fundamentals |

---

## Rework priority

| Severity | Score | Action |
|----------|-------|--------|
| P0 | &lt; 25 | Fix immediately — blocks delivery |
| P1 | &lt; 50 | Fix before delivery |
| P2 | &lt; 75 | Review and fix |
| P3 | ≥ 75 | Low priority |

### Common error codes

| Code | Fix |
|------|-----|
| SQL_EXEC_ERROR | Fix SQL syntax/columns/functions |
| SQL_WRONG_COLUMN | Check selected columns |
| SQL_WRONG_TABLE | Check table selection |
| SQL_FILTER_ERROR | Check WHERE conditions |
| SQL_JOIN_ERROR | Add/fix JOIN |
| SQL_UNSAFE | Reject — non read-only SQL |

---

## Rework loop

1. Open rework queue → pick highest severity  
2. Trace task in `sql_scores.csv`  
3. Fix gold, model output, or review in raw CSV  
4. Re-run `python run_quality_check.py`  
5. Repeat until DELIVER  

---

## File locations

| What | Where |
|------|-------|
| Input tasks | `data/raw/tasks.csv` |
| Gold SQL | `data/raw/gold_sql.csv` |
| Model outputs | `data/raw/model_outputs.csv` |
| Reviews | `data/raw/human_reviews.csv` |
| Reviewers | `data/raw/reviewers.csv` |
| Single import | `data/import/batch_import.csv` |
| Scores | `data/processed/sql_scores.csv` |
| Batch decision | `data/processed/batch_score.json` |
| Rework | `data/processed/rework_queue.csv` |
| Report | `reports/output/{batch_id}_quality_report.md` |

---

## Scaling quick reference

| 15 tasks | 100 tasks |
|----------|-----------|
| Review all rows | Rework queue + 10% sample only |
| Learn workflow | Same commands |
| ~30s pipeline | ~1–3 min pipeline |

See [06 — Scaling](06_SCALING.md).

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| DB not found | Run `python scripts/create_sample_db.py` |
| Validation error | Check missing columns in raw CSVs |
| All tasks fail execution | Verify SQLite snapshot matches gold SQL |
| Score unexpectedly low | Check `sql_scores.csv` error_codes column |
| Streamlit empty | Run `run_quality_check.py` first |

---

## Support docs

- [Documentation index](README.md)
- [Data schema](04_DATA_SCHEMA.md)
- [Implementation](03_IMPLEMENTATION.md)
