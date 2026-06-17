# 01 — Overview

## What we have

The **Quality Intelligence Layer** is a delivery-readiness system for AI evaluation projects. It sits above evaluation tasks, gold SQL labels, model outputs, and human reviews, and answers one question before client delivery:

> **Is this evaluation batch good enough to deliver?**

It is **not** an annotation platform. It is a **quality gate** that produces:

- Overall batch quality score  
- Delivery recommendation (`DELIVER`, `DELIVER_WITH_CAVEATS`, `REWORK`, `REJECT_BATCH`)  
- Prioritized rework queue  
- Per-task SQL scores and error codes  
- Reviewer calibration signals  
- Client-ready quality report  

**Tech stack (v1):** Python, pandas, SQLite, CSV files, optional Streamlit dashboard.

---

## Why we have it

Evaluation teams optimize for **throughput** (tasks completed). Clients care about **trust** (is the eval correct, consistent, and auditable?).

Without a quality layer:

- Weak gold labels ship to clients  
- Model errors repeat across batches unnoticed  
- Reviewer drift is invisible  
- Delivery decisions are subjective (“looks fine”)  
- Rework happens after client complaints — expensive and risky  

With a quality layer:

- Broken gold is caught before model scoring  
- SQL is executed on a frozen database — objective comparison  
- Failures are categorized (`SQL_EXEC_ERROR`, `SQL_WRONG_COLUMN`, etc.)  
- Delivery is a documented decision with a report  

---

## Who it is for

| Role | Uses it for |
|------|-------------|
| Delivery lead | Go/no-go before client handoff |
| Domain expert | Gold label verification |
| Eval engineer | Model output quality trends |
| Reviewer lead | Calibration and rework prioritization |
| Client / stakeholder | Quality report as proof of rigor |

---

## What problem it solves (one line)

**Reduces the risk of shipping low-quality Text-to-SQL evaluation batches to clients.**

---

## Scope (v1)

**In scope:**

- Text-to-SQL batch analysis  
- Read-only SQL execution on frozen snapshot  
- CSV-based inputs (single import file planned)  
- Deterministic scoring (scripts, not AI agents)  
- 15-task learning sample → scale to 100+ tasks  

**Out of scope (deferred):**

- Annotation / labeling UI  
- Model training or inference  
- Live database connections  
- AI agent as final judge  
- Multi-tenant SaaS  

---

## Core concepts

| Term | Meaning |
|------|---------|
| **Task** | A natural-language question + schema context |
| **Gold SQL** | Expert-written correct SQL (answer key) |
| **Model output** | SQL predicted by an AI model |
| **Frozen snapshot** | Immutable database copy used for execution |
| **Batch** | A set of tasks delivered together (e.g. `B001`) |
| **Rework queue** | Tasks that must be fixed before delivery |
| **Delivery decision** | Automated recommendation from batch score + rules |

---

## Next steps

- **New operator:** Read [02 — Workflow](02_WORKFLOW.md) and [OPERATOR_RUNBOOK](OPERATOR_RUNBOOK.md)  
- **Developer:** Read [03 — Implementation](03_IMPLEMENTATION.md)  
- **Stakeholder:** Read [05 — Impact](05_IMPACT.md)  
