"""Export flat batch_import.csv from normalized raw CSVs (preview of Phase 2 ingest)."""

import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
OUT = ROOT / 'data' / 'import' / 'batch_import.csv'
SNAPSHOT_ID = 'sample_enterprise_v2026-06-12'

def main() -> None:
    tasks = pd.read_csv(RAW / 'tasks.csv').fillna('')
    gold = pd.read_csv(RAW / 'gold_sql.csv').fillna('')
    outputs = pd.read_csv(RAW / 'model_outputs.csv').fillna('')
    reviews = pd.read_csv(RAW / 'human_reviews.csv').fillna('')
    reviewers = pd.read_csv(RAW / 'reviewers.csv').fillna('')

    df = outputs.merge(reviews, on=['task_id', 'output_id'], how='left', suffixes=('', '_review'))
    df = df.merge(tasks, on='task_id', how='left', suffixes=('', '_task'))
    df = df.merge(gold, on='task_id', how='left', suffixes=('', '_gold'))
    df = df.merge(reviewers, on='reviewer_id', how='left', suffixes=('', '_rev'))

    df['snapshot_id'] = SNAPSHOT_ID
    df['reviewer_role'] = df['role']

    cols = [
        'batch_id', 'task_id', 'db_id', 'snapshot_id', 'question', 'expected_intent', 'schema_context',
        'difficulty', 'domain', 'ambiguity_flag', 'ambiguity_reason', 'task_status',
        'gold_id', 'gold_sql', 'gold_review_status', 'assumptions',
        'output_id', 'model_name', 'run_id', 'predicted_sql',
        'review_id', 'reviewer_id', 'reviewer_name', 'reviewer_role', 'calibration_score',
        'verdict', 'correctness_score', 'clarity_score', 'severity', 'error_codes', 'comments',
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df[cols].to_csv(OUT, index=False)
    print(f'Wrote {OUT} ({len(df)} rows)')


if __name__ == '__main__':
    main()
