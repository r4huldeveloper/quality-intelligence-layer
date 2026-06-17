Quality Intelligence Layer for AI Evaluation Projects

Text-to-SQL / Enterprise Data-Agent Evaluation MVP



Executable build document for a solo prototype at Deccan AI







1. How to Use This Document

Read Sections 2-4 to understand the exact MVP and architecture.

Use Sections 5-8 to create the data schema, rubric, gold labels, and SQL scoring logic.

Use Sections 9-11 to add human review, reviewer quality, dashboard, and client report generation.

Follow Section 12 as the 10-day execution plan.

Use Section 13 as the implementation folder structure and command sequence.

Use Section 14 as the internal pitch at Deccan AI.

Companion starter project: The zip file shipped with this document contains runnable starter code, sample CSVs, a SQLite sample database, scoring scripts, and an optional Streamlit app.

2. Product Definition

One-line definition: A Quality Intelligence Layer is a delivery-readiness system that sits above evaluation tasks, gold labels, model outputs, and human reviews, then tells the team what is deliverable, risky, ambiguous, or needs rework.



3. What to Build First

Build first: a Batch Quality Analyzer for Text-to-SQL evaluation batches.

Input: tasks.csv, gold_sql.csv, model_outputs.csv, human_reviews.csv, reviewers.csv, and a frozen database snapshot.

Processing: validate inputs, check SQL safety, parse SQL, execute gold and model SQL, compare results, score tasks, score reviewers, generate rework queue.

Output: Streamlit dashboard, batch_score.json, rework_queue.csv, reviewer_quality.csv, sql_scores.csv, and client_quality_report.md.

Scale target for first demo: 30-100 tasks. That is enough to prove internal value.

4. Scripts or AI Agent?



Decision: Do not start with an autonomous AI agent. Start with deterministic scripts and add agentic summarization only after the quality pipeline is stable.

5. V1 Scope: Compulsory vs Not Compulsory



6. Ideal Architecture

Input Files

  tasks.csv | gold_sql.csv | model_outputs.csv | human_reviews.csv | reviewers.csv

      |

      v

Ingestion Layer

  validate schema -> load into SQLite/DuckDB -> create processed tables

      |

      v

SQL Evaluation Layer

  safety check -> parse SQL -> execute gold SQL -> execute model SQL -> compare results

      |

      v

Quality Engine

  task score -> batch score -> error taxonomy -> reviewer reliability -> rework queue

      |

      +----------------------------+

      |                            |

      v                            v

Streamlit Dashboard           Report Generator

  batch overview              client quality report

  task explorer               rework summary

  reviewer quality            methodology + limitations



7. Data Schema

Use CSV files first. Load them into SQLite/DuckDB later if needed. The starter project uses CSV plus SQLite.

tasks.csv

task_id, batch_id, db_id, question, expected_intent, schema_context, difficulty, domain, 

ambiguity_flag, ambiguity_reason, task_status



gold_sql.csv

gold_id, task_id, gold_sql, gold_author, gold_review_status, assumptions



model_outputs.csv

output_id, task_id, model_name, run_id, prompt_version, predicted_sql, raw_model_response, 

latency_ms



human_reviews.csv

review_id, task_id, output_id, reviewer_id, verdict, correctness_score, clarity_score, 

ambiguity_score, severity, error_codes, reviewer_confidence, comments



reviewers.csv

reviewer_id, reviewer_name, role, domain_expertise, calibration_score, active



sql_scores.csv

score_id, task_id, output_id, safety_valid, parse_valid, execution_valid, result_match, 

table_match_score, column_match_score, final_sql_score, error_codes



rework_queue.csv

rework_id, task_id, question, severity, final_sql_score, reason, suggested_action, status



8. Rubric and Error Taxonomy

8.1 Task Quality Rubric



8.2 SQL Output Rubric



8.3 Error Taxonomy



9. Gold Label Creation Workflow

Freeze the database snapshot used for evaluation.

Write the natural-language task and expected business intent.

Write canonical gold SQL.

Execute the gold SQL against the frozen snapshot.

Store the result hash and result preview.

Write assumptions explicitly.

Have one expert verify the gold SQL.

Have a second expert verify hard or ambiguous tasks.

Mark final status as gold_verified, needs_adjudication, ambiguous, or reject.

Gold label record:

  task_id

  question

  database/schema version

  gold_sql

  expected_result_hash

  expected_result_preview

  assumptions

  reviewer_1_verdict

  reviewer_2_verdict

  adjudicator_verdict

  gold_status



10. SQL Scoring Method

10.1 Safety Gate

Reject or quarantine SQL containing:

DROP, DELETE, UPDATE, INSERT, ALTER, TRUNCATE, CREATE, MERGE, CALL, EXEC



For v1, allow only read-only SELECT or WITH queries.



10.2 Parse, Execute, Compare

Parse predicted SQL or run lightweight parse checks.

Execute gold SQL against the frozen database snapshot.

Execute predicted SQL against the same snapshot.

Normalize result dataframes: lowercase columns, normalize NULLs, sort rows when order is not important.

Compare column names, row counts, values, result hash, and similarity score.

Extract basic tables/columns to identify likely wrong-table or wrong-column errors.

10.3 Final Score Formula

final_sql_score =

  10 * parse_valid

+ 20 * execution_valid

+ 40 * result_match

+ 10 * table_match_score

+ 10 * column_match_score

+  5 * efficiency_score

+  5 * safety_score





11. Human Review and Reviewer Quality

11.1 Human Review Fields

reviewer_id

task_id

output_id

verdict: pass / fail / ambiguous / needs_adjudication

correctness_score: 1-5

clarity_score: 1-5

severity: P0 / P1 / P2 / P3

error_codes

reviewer_confidence: 1-5

comments



11.2 Reviewer Reliability Formula

reviewer_reliability =

  40% agreement_with_gold

+ 20% agreement_with_other_reviewers

+ 15% inverse_false_pass_rate

+ 15% taxonomy_accuracy

+ 10% comment_quality





Positioning note: Reviewer quality should be positioned as calibration support, not punishment.

12. Dashboard Specification



13. Client-Ready Quality Report

1. Executive summary

2. Batch scope

3. Delivery recommendation

4. Overall quality score

5. Methodology

6. SQL evaluation metrics

7. Human review metrics

8. Reviewer calibration summary

9. Top error categories

10. Rework queue summary

11. Sample failure cases

12. Limitations

13. Recommended next actions



13.1 Delivery Decision Rules



14. 10-Day Execution Plan



15. Folder Structure

quality-intelligence-layer/

  README.md

  requirements.txt

  config/

    scoring_weights.yaml

    error_taxonomy.yaml

    thresholds.yaml

  data/

    raw/

      tasks.csv

      gold_sql.csv

      model_outputs.csv

      human_reviews.csv

      reviewers.csv

    db_snapshots/

      sample_enterprise.sqlite

    processed/

      sql_scores.csv

      task_scores.csv

      batch_scores.csv

      reviewer_quality.csv

      rework_queue.csv

  src/

    validate_inputs.py

    safety.py

    sql_parse.py

    execute_sql.py

    compare_results.py

    score_sql.py

    reviewer_quality.py

    score_batch.py

    generate_rework_queue.py

    generate_report.py

  app/

    streamlit_app.py

  reports/

    output/

  tests/

  run_quality_check.py



16. Executable Command Sequence

# 1. Create environment

python -m venv .venv

source .venv/bin/activate        # Windows: .venv\Scripts\activate



# 2. Install dependencies

pip install -r requirements.txt



# 3. Run full pipeline

python run_quality_check.py



# 4. Open optional dashboard

streamlit run app/streamlit_app.py



# 5. Review outputs

data/processed/sql_scores.csv

data/processed/reviewer_quality.csv

data/processed/batch_score.json

data/processed/rework_queue.csv

reports/output/B001_quality_report.md



17. Implementation Steps in Plain English

Start with CSV contracts. Do not build database complexity before the schema stabilizes.

Run input validation before any scoring.

Reject unsafe SQL before parsing or execution.

Execute only on a frozen local database snapshot.

Store both raw execution outcome and normalized comparison results.

Use error codes instead of free-text-only failure reasons.

Compute task-level and batch-level scores separately.

Generate a rework queue before any dashboard work.

Add reviewer quality after basic SQL scoring works.

Generate a report from processed outputs, not directly from raw data.

Keep every score explainable and traceable back to a task, model output, reviewer, and error code.

18. Internal Pitch at Deccan AI

Proposal: Quality Intelligence Layer for AI Evaluation Projects



I am proposing a lightweight internal prototype called the Quality Intelligence Layer for AI

 evaluation projects, starting with Text-to-SQL and enterprise data-agent evaluation.



The goal is to help teams answer a simple but important question before client delivery:



"Is this evaluation batch actually good enough to deliver?"



The prototype will ingest tasks, gold SQL, model outputs, and human reviews, then produce:

- an overall batch quality score,

- a list of bad, ambiguous, or low-quality tasks,

- repeated model error patterns,

- reviewer reliability signals,

- a prioritized rework queue,

- and a client-ready quality report.



This will not replace human experts. Instead, it will make expert review more auditable, 

measurable, and consistent.



The first version will be intentionally simple: Python, pandas, SQLite/DuckDB, SQLGlot, and 

Streamlit. It will run locally on CSV files and database snapshots. No large platform or AI 

agent is required for the MVP.



Why this matters:

1. It reduces the risk of sending low-quality evaluation batches to clients.

2. It helps identify weak gold labels before delivery.

3. It makes reviewer quality measurable.

4. It creates reusable quality intelligence across projects.

5. It can become a differentiator for Deccan AI's evaluation and human-data workflows.



I am not trying to build another annotation platform. I am building the quality layer that 

tells us whether an evaluation batch is trustworthy enough to deliver.



19. Risks and Limitations

Do not assume 100% scoring accuracy. The goal is high-confidence, auditable quality intelligence.

Gold labels can be wrong. Track gold health and adjudication status.

Result matching can miss semantically equivalent but differently formatted outputs unless normalization rules are strong.

Some enterprise questions are inherently ambiguous without business definitions.

Reviewer metrics need enough volume before they are trusted.

AI agents should assist with explanation and summarization, not final scoring in v1.

20. When to Add AI Agents Later



21. References and Benchmark Notes

Spider-style Text-to-SQL evaluation commonly uses exact match, component matching, and execution accuracy ideas. For enterprise use, result correctness and error explainability are more useful than exact string match alone.

BIRD-style enterprise-oriented Text-to-SQL evaluation highlights the importance of efficient SQL as well as correctness.

DuckDB is useful for local analytics over CSV/Parquet/Pandas, while SQLite is simpler for a zero-dependency sample implementation.

SQLGlot is useful for real SQL parsing, normalization, dialect handling, and component extraction. The starter kit uses a fallback parser so the MVP still runs even before SQLGlot logic is expanded.

22. Final Build Checklist

