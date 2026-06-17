# 04 — Data Schema

Input data contracts for batch evaluation. All files live under `data/raw/` unless using single import.

---

## ID conventions

| ID | Format | Unique | Links to |
|----|--------|--------|----------|
| `batch_id` | B001 | Per batch | All tasks in one run |
| `task_id` | T001 | Yes | Gold, outputs, reviews |
| `gold_id` | G001 | Yes | One gold per task |
| `output_id` | O001 | Yes | Model prediction |
| `review_id` | R001 | Yes | One review record |
| `reviewer_id` | REV_A | Yes | Reviewer roster |
| `snapshot_id` | text | Per DB freeze | Phase 2 metadata |

**Rule:** Every `task_id` in gold/outputs/reviews must exist in `tasks.csv`.

---

## File 1: `tasks.csv`

| Column | Required | Description |
|--------|----------|-------------|
| task_id | Yes | Unique task identifier |
| batch_id | Yes | Batch identifier (same for all rows) |
| db_id | Yes | Database reference (e.g. sample_enterprise) |
| question | Yes | Natural-language question |
| expected_intent | No | What correct answer should do |
| schema_context | No | Tables/columns hint for model |
| difficulty | Yes | easy / medium / hard |
| domain | No | e.g. sales, ops |
| ambiguity_flag | Yes | true / false |
| ambiguity_reason | No | Why ambiguous |
| task_status | Yes | active / reject |

---

## File 2: `gold_sql.csv`

| Column | Required | Description |
|--------|----------|-------------|
| gold_id | Yes | Unique gold record |
| task_id | Yes | Links to task |
| gold_sql | Yes | Canonical correct SQL |
| gold_author | No | Who wrote it |
| gold_review_status | Yes | gold_verified / needs_adjudication / ambiguous / reject |
| assumptions | No | Business rules assumed |

**Live rule:** Run `gold_sql` on frozen DB before setting `gold_verified`.

---

## File 3: `model_outputs.csv`

| Column | Required | Description |
|--------|----------|-------------|
| output_id | Yes | Unique output |
| task_id | Yes | Links to task |
| model_name | Yes | e.g. gpt-x |
| run_id | No | Model run batch |
| prompt_version | No | Prompt version used |
| predicted_sql | Yes | Model-generated SQL |
| raw_model_response | No | Full model response |
| latency_ms | No | Response time |

Multiple rows per `task_id` allowed (different models or runs).

---

## File 4: `human_reviews.csv`

| Column | Required | Description |
|--------|----------|-------------|
| review_id | Yes | Unique review |
| task_id | Yes | Links to task |
| output_id | Yes | Links to model output |
| reviewer_id | Yes | Links to reviewer |
| verdict | Yes | pass / fail / ambiguous / needs_adjudication |
| correctness_score | Yes | 1–5 |
| clarity_score | No | 1–5 |
| ambiguity_score | No | 1–5 |
| severity | Yes | P0 / P1 / P2 / P3 |
| error_codes | No | From taxonomy |
| reviewer_confidence | No | 1–5 |
| comments | No | Free text |

---

## File 5: `reviewers.csv`

| Column | Required | Description |
|--------|----------|-------------|
| reviewer_id | Yes | Unique reviewer |
| reviewer_name | Yes | Display name |
| role | No | expert / reviewer |
| domain_expertise | No | Area of expertise |
| calibration_score | Yes | 0–1 pre-calibration score |
| active | No | true / false |

---

## Single import format (Phase 2)

**File:** `data/import/batch_import.csv`

One row = one `(task + model output + review)` record. Columns combine all fields above plus `snapshot_id`.

When same task appears on multiple rows (multi-model), `task_id` / `gold_sql` repeat — ingest deduplicates by ID.

Template: `data/import/batch_import_template.csv` (created in Phase 1/2 build).

---

## Output files (generated)

| File | Description |
|------|-------------|
| `processed/sql_scores.csv` | Per-output SQL scores |
| `processed/reviewer_quality.csv` | Reviewer metrics |
| `processed/batch_score.json` | Batch score + decision |
| `processed/rework_queue.csv` | Tasks needing fix |
| `processed/gold_health.csv` | Phase 2: gold execution status |
| `reports/output/{batch_id}_quality_report.md` | Client report |

---

## 15-task sample mix (learning batch)

| Tasks | Type | Purpose |
|-------|------|---------|
| T001–T004, T006, T011 | Easy/medium passes | Baseline |
| T002, T003, T005, T012, T013 | Intentional failures | Rework queue demo |
| T014 | ambiguity_flag=true | Delivery blocker demo |
| T007–T010, T015 | Medium/hard variety | Realistic eval |

---

## Validation rules (Phase 2)

- No duplicate primary IDs  
- Every active task has `gold_verified` gold  
- Every active task has ≥1 model output  
- Every `review.output_id` exists in outputs  
- Single `batch_id` per import  
- `gold_review_status != reject` for active tasks  
