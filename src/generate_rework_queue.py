import pandas as pd
from src.common import read_csv, write_csv, PROCESSED


def severity_from_score(score):
    if score < 25: return 'P0'
    if score < 50: return 'P1'
    if score < 75: return 'P2'
    return 'P3'


def suggested_action(error_codes):
    codes = str(error_codes)
    if 'SQL_EXEC_ERROR' in codes: return 'Fix executable SQL syntax/functions/columns.'
    if 'SQL_WRONG_TABLE' in codes: return 'Review table selection and schema grounding.'
    if 'SQL_WRONG_COLUMN' in codes: return 'Review selected columns and aliases.'
    if 'SQL_RESULT_MISMATCH' in codes: return 'Compare result rows against gold and inspect filters/joins.'
    if 'SQL_UNSAFE' in codes: return 'Reject unsafe SQL and regenerate with read-only constraints.'
    return 'Review manually.'


def main():
    tasks = read_csv('tasks.csv')
    scores = pd.read_csv(PROCESSED / 'sql_scores.csv')
    merged = scores.merge(tasks[['task_id','question','difficulty','domain']], on='task_id', how='left')
    rework = merged[(merged['final_sql_score'] < 80) | (merged['error_codes'].fillna('') != '')].copy()
    rework['rework_id'] = ['RW_' + str(i+1).zfill(3) for i in range(len(rework))]
    rework['severity'] = rework['final_sql_score'].apply(severity_from_score)
    rework['reason'] = rework['error_codes'].fillna('').replace('', 'Low score or manual review needed')
    rework['suggested_action'] = rework['error_codes'].apply(suggested_action)
    rework['status'] = 'open'
    cols = ['rework_id','task_id','question','severity','final_sql_score','reason','suggested_action','status']
    write_csv(rework[cols], 'rework_queue.csv')
    print('Wrote data/processed/rework_queue.csv')

if __name__ == '__main__':
    main()
