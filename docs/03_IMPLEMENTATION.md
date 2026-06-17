# 03 — Implementation

Technical architecture and code map for developers and operators who need to understand how the system works internally.

---

## Architecture

```mermaid
flowchart TB
    subgraph inputs [Inputs]
        CSV[data/raw CSVs or batch_import]
        DB[data/db_snapshots/*.sqlite]
    end

    subgraph pipeline [Pipeline run_quality_check.py]
        V[validate_inputs.py]
        SQ[score_sql.py]
        RQ[reviewer_quality.py]
        SB[score_batch.py]
        GR[generate_rework_queue.py]
        RP[generate_report.py]
    end

    subgraph outputs [Outputs]
        PS[data/processed/]
        RP2[reports/output/]
    end

    CSV --> V --> SQ
    DB --> SQ
    SQ --> RQ --> SB --> GR --> RP
    SQ --> PS
    SB --> PS
    GR --> PS
    RP --> RP2
```

---

## Pipeline stages

### 1. `validate_inputs.py`

- Checks required columns exist in each raw CSV  
- **Phase 2:** duplicate IDs, referential integrity, missing gold  

### 2. `score_sql.py` (core)

For each model output joined with gold SQL:

| Step | Module | Output |
|------|--------|--------|
| Safety | `safety.py` | Block DELETE/DROP/etc. |
| Parse | `sql_parse.py` | Valid SQL structure |
| Execute gold | `execute_sql.py` | Gold result dataframe |
| Execute pred | `execute_sql.py` | Model result dataframe |
| Compare | `compare_results.py` | `result_match`, similarity |
| Score | `score_sql.py` | `final_sql_score` 0–100 |
| Error codes | `score_sql.py` | `SQL_EXEC_ERROR`, etc. |

**Score formula (current):**

```
final_sql_score =
  10 * parse_valid
+ 20 * execution_valid
+ 40 * result_match
+ 10 * table_match_score
+ 10 * column_match_score
+  5 * efficiency_score
+  5 * safety_score
```

Config mirror: `config/scoring_weights.yaml` (Phase 2: wire to code).

### 3. `reviewer_quality.py`

- Compares human `verdict` to auto `result_match`  
- Outputs `reviewer_reliability_score`  
- **Note:** measures agreement with auto-scorer, not independent gold (Phase 2: relabel in report)  

### 4. `score_batch.py`

- Aggregates task scores  
- Computes `batch_score` (65% SQL + 20% human + 15% ambiguity inverse)  
- Applies `decide()` → delivery recommendation  
- Thresholds: `config/thresholds.yaml` (Phase 2: load from YAML + hard blockers)  

### 5. `generate_rework_queue.py`

- Tasks with `final_sql_score < 80` or any error code  
- Severity from score: P0 (&lt;25), P1 (&lt;50), P2 (&lt;75), P3 (else)  
- `suggested_action` from error taxonomy  

### 6. `generate_report.py`

- Markdown client report from processed outputs  
- Executive summary, metrics, rework list, limitations  

---

## Code map

| File | Purpose |
|------|---------|
| `run_quality_check.py` | Main entrypoint |
| `src/common.py` | Paths, read/write CSV helpers |
| `src/validate_inputs.py` | Input schema validation |
| `src/safety.py` | Read-only SQL gate |
| `src/sql_parse.py` | Parse + table/column extraction |
| `src/execute_sql.py` | Run SQL on SQLite snapshot |
| `src/compare_results.py` | Normalize + compare dataframes |
| `src/score_sql.py` | Per-output SQL scoring |
| `src/reviewer_quality.py` | Reviewer metrics |
| `src/score_batch.py` | Batch score + decision |
| `src/generate_rework_queue.py` | Rework list |
| `src/generate_report.py` | Client report |
| `app/streamlit_app.py` | Dashboard |
| `scripts/create_sample_db.py` | Create sample SQLite DB |
| `config/thresholds.yaml` | Delivery thresholds |
| `config/scoring_weights.yaml` | Score weights |
| `config/error_taxonomy.yaml` | Error code definitions |

---

## Phase 2 additions (planned)

| File | Purpose |
|------|---------|
| `src/ingest_batch.py` | Single CSV → 5 raw files |
| `src/gold_health.py` | Verify gold SQL before model scoring |
| `src/audit_log.py` | Append-only run history |
| `config/comparison.yaml` | Float tolerance, NULL handling |

Updated pipeline:

```python
validate_all()
gold_health()        # NEW
score_sql()
reviewer_quality()
score_batch()        # reads blockers
generate_rework_queue()
generate_report()
audit_log()          # NEW
```

---

## Database

- **Path:** `data/db_snapshots/sample_enterprise.sqlite`  
- **Tables:** `customers`, `orders`, `snapshot_meta`  
- **Rule:** frozen — never mutate during batch evaluation  
- **Phase 3:** route by `db_id` + `snapshot_id`  

---

## Tests

| Test | Covers |
|------|--------|
| `tests/test_safety.py` | Unsafe SQL rejection |
| `tests/test_compare_results.py` | Row-order insensitive match |

Phase 2: column reorder, float tolerance, gold health, ingest validation.

---

## Dependencies

```
pandas>=2.0.0
pyyaml>=6.0.0
streamlit>=1.30.0
sqlglot>=23.0.0
```

---

## Known limitations (current MVP)

- Single hardcoded DB path (`common.DB_PATH`)  
- Column order must match for `result_match` (Phase 2 fix)  
- No gold health pre-check  
- YAML configs partially unwired  
- No audit log  
- Reviewer metrics circular with auto-scorer  

See [07 — Optimization](07_OPTIMIZATION.md) for remediation priority.
