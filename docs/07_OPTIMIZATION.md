# 07 — Optimization

Time, cost, and risk efficiency — how to run this system with minimal overhead and near-zero delivery risk.

---

## Optimization goals

| Goal | Target |
|------|--------|
| **Time** | Minutes to gate a batch, not hours of manual review |
| **Cost** | Reviewers only on exceptions, not every row |
| **Risk** | Near-zero bad deliveries via hard gates |

---

## Time optimization

### Pipeline automation

| Manual | Automated |
|--------|-----------|
| Eyeball 100 SQL results | Execute + compare in `score_sql.py` |
| Hunt for bad tasks | `rework_queue.csv` prioritized by severity |
| Write client summary | `generate_report.py` |
| Track decision | Phase 2: `audit_log.py` |

**Run time:** 15 tasks &lt; 30s, 100 tasks ~1–3 min locally.

### Human time

| Policy | Savings |
|--------|---------|
| Exception-only review | ~60–70% less review time at 100 tasks |
| Gold verified once upfront | Avoid re-scoring bad answer keys |
| Rework by severity (P0 first) | Fix blockers before polish |
| Batch gold writing in groups of 25 | Less context switching |

### Operator time

| Now | Phase 2 |
|-----|---------|
| Edit 5 CSVs | Edit 1 `batch_import.csv` |
| Manual ID cross-check | Ingest validates links |
| Remember thresholds | YAML-driven config |

---

## Cost optimization

### Avoid expensive failure modes

| Failure | Cost | Prevention |
|---------|------|------------|
| Bad batch to client | Very high | Delivery gate + rework |
| Wrong gold labels | High | Gold health (Phase 2) |
| Full re-review of passes | Medium | Exception-only policy |
| Rebuilding architecture | High | Phased plan — scripts first |

### Build vs defer

| Build now (high ROI) | Defer (low ROI now) |
|----------------------|---------------------|
| Gold health gate | AI agent summarization |
| Single import ingest | Annotation UI |
| Stronger compare | PostgreSQL warehouse |
| Audit log | Multi-tenant SaaS |
| Hard delivery blockers | Semantic SQL equivalence engine |

---

## Risk optimization

### Hard gates (Phase 2)

Block `DELIVER` when:

- Gold health fails on any active task  
- Open rework with severity P0 or P1  
- `ambiguity_rate` above threshold  
- `critical_fail_rate` above threshold  

### Process gates

| Gate | When |
|------|------|
| Freeze snapshot | Before any gold writing |
| Verify gold executes | Before model scoring |
| Pipeline run | Before delivery meeting |
| Lead sign-off | On `DELIVER_WITH_CAVEATS` |
| Audit archive | After every run (Phase 2) |

### Scoring trust model

```
Deterministic scripts (v1)  →  auditable, explainable
AI agent judge (deferred)   →  fast but not trustworthy for final gate
Human adjudication          →  only for ambiguous / disputed cases
```

---

## Technical optimization roadmap

### Priority 1 (Phase 2) — highest impact

1. **Gold health** — prevents poisoned batches  
2. **Column-set compare** — fewer false failures → less rework time  
3. **Config wiring** — tune thresholds without code changes  
4. **Ingest validation** — catch bad data before scoring  

### Priority 2 (Phase 3)

5. **`db_id` routing** — multi-client without code fork  
6. **Parallel SQL execution** — speed at 500+ tasks  
7. **Adjudication queue** — reviewer disagreements  

### Priority 3 (future)

8. API ingest endpoint  
9. Integration with labeling tools  
10. Trend dashboard across batches  

---

## Comparison rules optimization

Current MVP is strict (column order must match). Phase 2 upgrades:

| Edge case | Fix | Time saved |
|-----------|-----|------------|
| Column reorder | Column-set match | Fewer false rework items |
| Float rounding | Configurable tolerance | Fewer manual overrides |
| NULL vs empty | Explicit NULL token | Consistent matching |
| Row order | Already sorted | — |

---

## Reviewer metrics optimization

**Current:** `reviewer_quality.py` compares to auto-scorer.

**Optimized use:**

- Use as **calibration hint**, not punishment  
- Do not block delivery on reviewer scores alone  
- Phase 2: compare to adjudicated gold on calibration set  

---

## Metrics to optimize over time

| Metric | Target direction |
|--------|------------------|
| Rework queue size | Decrease (better gold + models) |
| False rework rate | Decrease (better compare rules) |
| Time REWORK → DELIVER | Decrease (process maturity) |
| Auto-pass rate | Increase (model quality) |
| Gold health failures | Zero before scoring |
| Client delivery incidents | Zero |

---

## Quick wins you can do today

1. Run pipeline on 15-task sample — baseline metrics  
2. Fix only P1 rework items first — fastest score improvement  
3. Document `snapshot_id` on every batch — prevents DB drift  
4. Keep copy of `processed/` per run with date suffix — free audit trail until Phase 2  

---

## Summary

| Dimension | Strategy |
|-----------|----------|
| Time | Automate scoring; humans on exceptions only |
| Cost | Scripts not platforms; defer low-ROI features |
| Risk | Gold health + hard gates + frozen snapshots + audit log |

See [02 — Workflow](02_WORKFLOW.md) for daily execution and [06 — Scaling](06_SCALING.md) for growth path.
