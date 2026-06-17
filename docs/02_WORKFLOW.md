# 02 — Workflow

End-to-end workflow for running a quality check on an evaluation batch. Same process for **15 tasks or 100 tasks** — only volume changes.

---

## Workflow diagram

```mermaid
flowchart TB
    subgraph prep [Preparation]
        A[Freeze DB snapshot]
        B[Write tasks + gold SQL]
        C[Collect model SQL outputs]
        D[Add human reviews]
    end

    subgraph input [Input]
        E[Save CSVs in data/raw or batch_import.csv]
    end

    subgraph run [Run pipeline]
        F[python run_quality_check.py]
    end

    subgraph outputs [Read outputs]
        G[batch_score.json]
        H[rework_queue.csv]
        I[quality report .md]
    end

    subgraph loop [Until green]
        J[Fix bad rows]
        K[Re-run pipeline]
    end

    prep --> input --> run --> outputs
    outputs -->|REWORK| loop --> run
    outputs -->|DELIVER| L[Ship batch + report]
```



---

## Phase A — One-time setup

```powershell
cd quality-intelligence-layer
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python scripts/create_sample_db.py
```

Confirm: `data/db_snapshots/sample_enterprise.sqlite` exists.

---

## Phase B — Create batch data (you)

### B1. Freeze the database

- Export client or sample data to SQLite  
- Save under `data/db_snapshots/`  
- **Never modify** during a batch run  
- Record `snapshot_id` (e.g. `sample_enterprise_v2026-06-12`)

### B2. Write tasks

For each task record:

- `task_id` — unique (T001, T002, …)  
- `question` — natural language  
- `expected_intent` — what correct SQL should do  
- `schema_context` — tables/columns allowed  
- `difficulty` — easy / medium / hard  
- `ambiguity_flag` — true if question is ambiguous

### B3. Write gold SQL

For each task:

- Write canonical SQL  
- **Run it manually** against the frozen DB — must succeed  
- Set `gold_review_status = gold_verified`  
- Document `assumptions`

### B4. Add model outputs

- One row per (task, model, run)  
- `predicted_sql` — what the model returned

### B5. Add human reviews

- `verdict` — pass / fail / ambiguous  
- `correctness_score` — 1–5  
- `severity` — P0–P3 for failures

### B6. Save files

**Today:** 5 files in `data/raw/` (see [04 — Data Schema](04_DATA_SCHEMA.md))  

**Phase 2:** One `data/import/batch_import.csv` → ingest splits to raw files  

---

## Phase C — Run quality gate

```powershell
python run_quality_check.py
```

Pipeline order:

1. Validate inputs
2. Score SQL (safety → parse → execute → compare)
3. Reviewer quality
4. Batch score + delivery decision
5. Rework queue
6. Client report

---

## Phase D — Read outputs (in this order)


| #   | File                                    | What to look for                   |
| --- | --------------------------------------- | ---------------------------------- |
| 1   | `data/processed/batch_score.json`       | `batch_score`, `delivery_decision` |
| 2   | `data/processed/rework_queue.csv`       | Tasks to fix, severity             |
| 3   | `data/processed/sql_scores.csv`         | Per-task error codes               |
| 4   | `reports/output/B001_quality_report.md` | Summary for stakeholders           |
| 5   | Streamlit dashboard                     | Visual overview (optional)         |


### Delivery decisions


| Decision               | Action                                |
| ---------------------- | ------------------------------------- |
| `DELIVER`              | Batch ready — attach report           |
| `DELIVER_WITH_CAVEATS` | Ship with documented limitations      |
| `REWORK`               | Fix rework queue items, re-run        |
| `REJECT_BATCH`         | Stop — fix gold or fundamental issues |


---

## Phase E — Rework loop

1. Open `rework_queue.csv` — sort by severity (P0 first)
2. For each item, trace: `task_id` → question → gold → model SQL → `error_codes`
3. Fix the right layer:
  - Gold wrong → update `gold_sql.csv`  
  - Model wrong → new model run → `model_outputs.csv`  
  - Review wrong → update `human_reviews.csv`
4. Re-run `python run_quality_check.py`
5. Compare new `batch_score` to previous run
6. Repeat until `DELIVER` or signed-off `DELIVER_WITH_CAVEATS`

---

## Phase F — Delivery package

When gate is green, ship:

1. Evaluation dataset (per client contract)
2. `{batch_id}_quality_report.md`
3. Internal: `sql_scores.csv`, rework resolution notes
4. Phase 2+: audit log from `audit/runs/`

---

## 15-task learning exercise (recommended)


| Day | Activity                                                   |
| --- | ---------------------------------------------------------- |
| 1   | Setup + run pipeline on sample batch                       |
| 2   | Read all outputs; manually trace 3 failing tasks           |
| 3   | Fix 2 rework items, re-run, confirm score improves         |
| 4   | Edit one task in CSV, re-run, confirm pipeline picks it up |
| 5   | Present report + dashboard                                 |


When comfortable → scale using [06 — Scaling](06_SCALING.md).

---

## Roles (can be one person solo)


| Role              | Responsibility             |
| ----------------- | -------------------------- |
| Task author       | Questions + schema context |
| Gold expert       | Answer key SQL             |
| Eval engineer     | Model outputs              |
| Reviewer          | Human verdicts             |
| Pipeline operator | Run script, manage rework  |
| Delivery lead     | Final sign-off             |


