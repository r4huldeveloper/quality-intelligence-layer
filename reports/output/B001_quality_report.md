# Client Quality Report - B001

Generated: 2026-06-17

## Executive Summary
Overall quality score: **78.87/100**
Delivery recommendation: **REWORK**
Tasks evaluated: **15**

## Key Metrics
- parse_valid_rate: 1.0
- execution_valid_rate: 0.8
- result_match_rate: 0.6
- critical_fail_rate: 0.2
- ambiguity_rate: 0.0667
- avg_sql_score: 78.47

## Top Error Categories
- SQL_WRONG_COLUMN: 3
- SQL_EXEC_ERROR: 3

## Rework Queue Summary
6 tasks should be reviewed or reworked before delivery.
- T002 [P2]: SQL_WRONG_COLUMN - Review selected columns and aliases.
- T003 [P1]: SQL_EXEC_ERROR - Fix executable SQL syntax/functions/columns.
- T005 [P1]: SQL_EXEC_ERROR - Fix executable SQL syntax/functions/columns.
- T010 [P2]: SQL_WRONG_COLUMN - Review selected columns and aliases.
- T012 [P2]: SQL_WRONG_COLUMN - Review selected columns and aliases.
- T013 [P1]: SQL_EXEC_ERROR - Fix executable SQL syntax/functions/columns.

## Reviewer Quality Summary
- REV_A: reliability=0.884, agreement=0.833, reviews=6
- REV_B: reliability=0.976, agreement=1.0, reviews=6
- REV_C: reliability=0.96, agreement=1.0, reviews=3

## Limitations
- This report is a delivery-readiness indicator, not absolute truth.
- Gold labels must be periodically audited.
- Result matching may need task-specific tolerance rules for production.
- Human adjudication is required for ambiguous or business-context-heavy tasks.