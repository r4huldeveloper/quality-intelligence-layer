import pandas as pd
from src.common import read_csv, write_csv
from src.safety import safety_errors
from src.sql_parse import parse_valid, extract_tables, extract_columns
from src.execute_sql import run_sql
from src.compare_results import compare_dataframes


def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    return len(a & b) / max(1, len(a | b))


def infer_error_codes(row) -> list[str]:
    codes = []
    if not row['safety_valid']:
        codes.append('SQL_UNSAFE')
    if not row['parse_valid']:
        codes.append('SQL_PARSE_ERROR')
    if row['parse_valid'] and not row['execution_valid']:
        codes.append('SQL_EXEC_ERROR')
    if row['execution_valid'] and not row['result_match']:
        if row['table_match_score'] < 1:
            codes.append('SQL_WRONG_TABLE')
        elif row['column_match_score'] < 1:
            codes.append('SQL_WRONG_COLUMN')
        else:
            codes.append('SQL_RESULT_MISMATCH')
    return codes


def score_row(task_id, output_id, gold_sql, pred_sql):
    safe = len(safety_errors(pred_sql)) == 0
    pvalid = parse_valid(pred_sql) if safe else False
    gold_run = run_sql(gold_sql)
    pred_run = run_sql(pred_sql) if safe else {'ok': False, 'df': None, 'error': 'Unsafe SQL', 'execution_ms': 0}
    execution_valid = bool(pred_run['ok'])

    if gold_run['ok'] and pred_run['ok']:
        cmp = compare_dataframes(gold_run['df'], pred_run['df'])
    else:
        cmp = {
            'column_match': False,
            'row_count_match': False,
            'result_match': False,
            'result_similarity_score': 0,
            'gold_hash': '',
            'pred_hash': '',
        }

    gold_tables, pred_tables = extract_tables(gold_sql), extract_tables(pred_sql)
    gold_cols, pred_cols = extract_columns(gold_sql), extract_columns(pred_sql)
    table_match_score = jaccard(gold_tables, pred_tables)
    column_match_score = jaccard(gold_cols, pred_cols)
    efficiency_score = 1.0 if pred_run.get('execution_ms', 0) <= max(1000, gold_run.get('execution_ms', 0) * 5 + 100) else 0.5

    score = 0
    score += 10 if pvalid else 0
    score += 20 if execution_valid else 0
    score += 40 if cmp['result_match'] else 0
    score += 10 * table_match_score
    score += 10 * column_match_score
    score += 5 * efficiency_score
    score += 5 if safe else 0
    score = round(score, 2)

    row = {
        'score_id': f'SCORE_{output_id}',
        'task_id': task_id,
        'output_id': output_id,
        'safety_valid': safe,
        'parse_valid': pvalid,
        'execution_valid': execution_valid,
        'result_match': cmp['result_match'],
        'column_match': cmp['column_match'],
        'row_count_match': cmp['row_count_match'],
        'result_similarity_score': cmp['result_similarity_score'],
        'table_match_score': round(table_match_score, 4),
        'column_match_score': round(column_match_score, 4),
        'efficiency_score': efficiency_score,
        'final_sql_score': score,
        'gold_hash': cmp['gold_hash'],
        'pred_hash': cmp['pred_hash'],
        'execution_error': pred_run.get('error', ''),
    }
    row['error_codes'] = ';'.join(infer_error_codes(row))
    return row


def main():
    gold = read_csv('gold_sql.csv')
    outputs = read_csv('model_outputs.csv')
    merged = outputs.merge(gold[['task_id','gold_sql']], on='task_id', how='left')
    rows = []
    for _, r in merged.iterrows():
        rows.append(score_row(r['task_id'], r['output_id'], r['gold_sql'], r['predicted_sql']))
    df = pd.DataFrame(rows)
    write_csv(df, 'sql_scores.csv')
    print('Wrote data/processed/sql_scores.csv')

if __name__ == '__main__':
    main()
