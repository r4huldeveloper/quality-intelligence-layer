# Quality Intelligence Layer — Documentation

Central documentation for the Text-to-SQL Quality Intelligence Layer at Deccan AI.

**Start here if you are new:**

1. [01 — Overview](01_OVERVIEW.md) — What this is and why it exists  
2. [02 — Workflow](02_WORKFLOW.md) — Step-by-step execution (your daily guide)  
3. [OPERATOR_RUNBOOK](OPERATOR_RUNBOOK.md) — Quick checklist and commands  

**Go deeper:**

| Doc | Topic |
|-----|--------|
| [03 — Implementation](03_IMPLEMENTATION.md) | Architecture, code map, pipeline stages |
| [04 — Data Schema](04_DATA_SCHEMA.md) | CSV columns, IDs, import format |
| [05 — Impact](05_IMPACT.md) | Business value, risk reduction, delivery gate |
| [06 — Scaling](06_SCALING.md) | 15 → 100 tasks, review policy, growth path |
| [07 — Optimization](07_OPTIMIZATION.md) | Time, cost, and risk efficiency |

**Related:**

- [Planning doc (original MVP spec)](../planning/Quality_Intelligence_Layer_Text_to_SQL_MVP.md)
- [Project README](../README.md)

---

## Project layout

```
Personal Project - DECCAN AI/          ← Parent workspace (many projects)
└── quality-intelligence-layer/        ← This project
    ├── docs/                          ← You are here (start: README.md)
    ├── planning/                      ← Original product spec
    ├── data/
    │   ├── raw/                       ← Input CSVs (5 files, 15-task sample)
    │   ├── import/                    ← batch_import.csv (single flat file)
    │   ├── processed/                 ← Scores, rework queue (generated)
    │   └── db_snapshots/              ← Frozen SQLite DB
    ├── scripts/
    │   ├── create_sample_db.py        ← Create DB snapshot
    │   └── export_batch_import.py     ← Raw CSVs → flat import file
    ├── src/                           ← Pipeline scripts
    ├── app/                           ← Streamlit dashboard
    ├── config/                        ← Thresholds, weights, taxonomy
    ├── reports/output/                ← Client quality reports
    └── run_quality_check.py           ← Main entrypoint
```

---

## Quick commands

Run from the project root (`quality-intelligence-layer/`):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python scripts/create_sample_db.py
python run_quality_check.py
python -m streamlit run app/streamlit_app.py
```

---

## Current phase

| Phase | Status | Focus |
|-------|--------|--------|
| Phase 1 | In progress | 15-task quality sample + docs + runnable pipeline |
| Phase 2 | Planned | Single import ingest, gold health, hard delivery gates |
| Phase 3 | Later (you) | Scale to 100 tasks using same workflow |
