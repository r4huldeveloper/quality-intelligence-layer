# Quality Intelligence Layer — Text-to-SQL

Delivery-readiness quality gate for Text-to-SQL evaluation batches.

**Full documentation:** [`docs/README.md`](docs/README.md) — workflow, implementation, scaling, optimization.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python scripts/create_sample_db.py
python run_quality_check.py
python -m streamlit run app/streamlit_app.py
```

## Sample batch

The repo includes a **15-task quality sample** (`B001`) with intentional passes and failures so you can learn the rework loop.

| Step | Command / file |
|------|----------------|
| Create DB | `python scripts/create_sample_db.py` |
| Run gate | `python run_quality_check.py` |
| Read decision | `data/processed/batch_score.json` |
| Fix list | `data/processed/rework_queue.csv` |
| Report | `reports/output/B001_quality_report.md` |

## Inputs

**Option A — five normalized files** in `data/raw/`:

- `tasks.csv`, `gold_sql.csv`, `model_outputs.csv`, `human_reviews.csv`, `reviewers.csv`

**Option B — single flat file** in `data/import/`:

- `batch_import.csv` (export with `python scripts/export_batch_import.py`)
- Phase 2 will add `ingest_batch.py` to split this back into raw files automatically

Database snapshot (frozen, do not edit during a batch):

- `data/db_snapshots/sample_enterprise.sqlite`
- `snapshot_id`: `sample_enterprise_v2026-06-12`

## Outputs

Generated under `data/processed/` and `reports/output/`:

- `sql_scores.csv` — per-task SQL scores and error codes
- `reviewer_quality.csv` — reviewer calibration signals
- `batch_score.json` — score + `delivery_decision`
- `rework_queue.csv` — prioritized fix list
- `B001_quality_report.md` — client-ready summary

## Operator guide

See [`docs/OPERATOR_RUNBOOK.md`](docs/OPERATOR_RUNBOOK.md) for the daily checklist and rework loop.

## Important

This is an MVP. Treat the score as a delivery-readiness signal, not absolute truth. The system is auditable, measurable, and human-overridable.
