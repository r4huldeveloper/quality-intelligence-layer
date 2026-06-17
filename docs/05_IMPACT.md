# 05 — Impact

Business value, risk reduction, and why this layer matters for Deccan AI evaluation delivery.

---

## Problem without a quality layer

| Risk | Consequence |
|------|-------------|
| Weak gold labels | Client discovers wrong answer keys — credibility loss |
| Repeated model errors | Same failure pattern across batch — looks careless |
| Reviewer inconsistency | Pass/fail depends on who reviewed — not auditable |
| Subjective delivery | "Looks fine" — no evidence |
| Late rework | Fixes after client review — 10x cost |

---

## Impact with a quality layer

| Outcome | How |
|---------|-----|
| **Lower delivery risk** | Automated gate blocks REWORK/REJECT batches |
| **Auditable decisions** | Score + report + (Phase 2) audit log |
| **Faster rework** | Prioritized queue with error codes and severity |
| **Gold quality visibility** | Phase 2: gold health catches bad answer keys first |
| **Reviewer calibration** | Metrics surface drift (support tool, not punishment) |
| **Client trust** | Quality report proves methodology and limitations |
| **Reusable intelligence** | Error patterns across batches inform training and prompts |

---

## Delivery gate impact

Before client handoff, the system answers:

1. What is the overall batch quality score?  
2. What percentage of SQL executes and matches gold results?  
3. Which tasks are broken and why?  
4. Should we DELIVER, ship with caveats, or REWORK?  

**Sample batch result (B001, 5 tasks):** Score 68.57 → `REWORK` — 3 tasks flagged before any client saw them.

---

## Who benefits

| Stakeholder | Impact |
|-------------|--------|
| **Delivery lead** | Objective go/no-go; defensible sign-off |
| **Client** | Higher trust in eval rigor; documented limitations |
| **Reviewers** | Clear priorities; less random re-review |
| **Engineering** | Error taxonomy → model/prompt improvements |
| **Leadership** | Differentiator vs competitors who only measure throughput |

---

## What this is NOT

- Not a replacement for human experts  
- Not a guarantee of 100% correctness  
- Not a labeling platform  
- Not an AI judge replacing execution-based scoring  

**Positioning:** Makes expert review more **auditable, measurable, and consistent**.

---

## Internal pitch (Deccan AI)

> We are building the quality layer that tells us whether an evaluation batch is trustworthy enough to deliver — not another annotation platform.

**Five value points:**

1. Reduces risk of low-quality batches reaching clients  
2. Identifies weak gold labels before delivery  
3. Makes reviewer quality measurable  
4. Creates reusable quality intelligence across projects  
5. Potential differentiator for Deccan evaluation workflows  

---

## Metrics to track over time

| Metric | Why it matters |
|--------|----------------|
| `delivery_decision` rate per batch | Are we shipping too early? |
| `critical_fail_rate` | Widespread quality issues |
| `result_match_rate` | Model accuracy trend |
| Rework queue size per batch | Operational load |
| Gold health failures | Answer key quality |
| Time from REWORK → DELIVER | Process efficiency |

---

## ROI framing

| Investment | Return |
|------------|--------|
| ~1 week to runnable prototype | Prevent one bad client delivery incident |
| Minutes per pipeline run | Hours saved vs manual spot-checking 100 tasks |
| Exception-only review at scale | 60–70% less reviewer time (see [07 — Optimization](07_OPTIMIZATION.md)) |

---

## Next: how to scale impact

See [06 — Scaling](06_SCALING.md) for growing from 15 → 100 tasks without changing the workflow.
