# 06 — Scaling

How to grow from the **15-task learning sample** to **100+ tasks** without changing the workflow or architecture.

---

## Core principle

**Same workflow, more rows.**

```
15 tasks:  fill CSV → run → rework → deliver
100 tasks: fill CSV → run → rework → deliver
```

What changes at scale is **human review policy**, not the pipeline.

---

## Scaling stages

| Stage | Tasks | Who | Purpose |
|-------|-------|-----|---------|
| Learn | 15 | You | Understand workflow, rework loop, outputs |
| Prove | 30–50 | You + 1 reviewer | Internal demo, pitch credibility |
| Production | 100 | Team | Real client batch |
| Volume | 500+ | Team + automation | API model runs, ingest automation |

---

## 15 → 100: what stays the same

- Frozen DB snapshot per batch  
- Same CSV / import format  
- Same `run_quality_check.py`  
- Same outputs (scores, rework, report)  
- Same delivery decisions  

---

## 15 → 100: what changes

| At 15 | At 100 |
|-------|--------|
| Review every row manually | Review **rework queue + 10% sample** only |
| Edit CSVs directly | Prefer single `batch_import.csv` + ingest |
| Mental tracking of fixes | Audit log per run (Phase 2) |
| One person | Split: task author, gold expert, pipeline operator |

---

## Exception-only review policy (production)

**Auto-pass (no mandatory human re-review):**

- `result_match = true` AND `final_sql_score >= 80`

**Mandatory human review:**

- Every item in rework queue  
- All `ambiguity_flag = true` tasks  
- Gold adjudication disagreements  
- **10% random sample** of auto-passes (quality audit)

**Time saved:** At 100 tasks with ~30% failure rate, you review ~30 rework + ~7 sample ≈ 37 tasks instead of 100.

---

## Batch writing rhythm (100 tasks)

Write in chunks of **25 tasks** — easier to QA gold SQL.

| Week | Activity |
|------|----------|
| 1 | Tasks 1–25: questions + gold verified |
| 2 | Tasks 26–50 |
| 3 | Tasks 51–75 |
| 4 | Tasks 76–100 + model batch run |
| 5 | Pipeline + rework cycles |

---

## Multi-model scaling

Same `task_id`, different `output_id` per model:

```
T001, gpt-x,  O001, SELECT ...
T001, claude, O016, SELECT ...
```

Ingest deduplicates task/gold; keeps both outputs. No schema change.

---

## Multi-reviewer scaling

Same `output_id`, different `review_id` per reviewer:

```
O001, REV_A, pass
O001, REV_B, fail  → triggers adjudication
```

Phase 2: flag disagreements in report.

---

## Performance expectations

| Batch size | Pipeline runtime (local) | Notes |
|------------|--------------------------|-------|
| 15 | &lt; 30 seconds | Learning sample |
| 100 | 1–3 minutes | SQLite execution bound |
| 500+ | Consider parallel execution | Future optimization |

---

## Scaling checklist

Before scaling to 100:

- [ ] Completed one full rework cycle on 15-task sample  
- [ ] Understand every output file  
- [ ] Gold SQL verified on snapshot for all tasks  
- [ ] `snapshot_id` recorded  
- [ ] Exception-only review policy agreed  
- [ ] Phase 2 gold health enabled (recommended)  

During 100-task batch:

- [ ] Write gold in batches of 25  
- [ ] Run model via API batch export  
- [ ] Ingest → pipeline → rework only  
- [ ] 10% sample audit on auto-passes  
- [ ] Archive audit log + report per run  

---

## When to add infrastructure

| Trigger | Action |
|---------|--------|
| 100+ tasks weekly | Phase 2 ingest + audit log |
| Multiple clients | `db_id` snapshot routing |
| Multiple reviewers | Adjudication workflow |
| Compliance requests | Append-only audit + signed reports |
| &gt;500 tasks | Parallel SQL execution, DB backend |

---

## What NOT to do when scaling

- Do not skip gold verification to go faster  
- Do not mutate DB snapshot mid-batch  
- Do not auto-DELIVER ambiguous tasks  
- Do not add AI agent scoring to replace execution checks  
- Do not merge batches with different snapshot versions  
