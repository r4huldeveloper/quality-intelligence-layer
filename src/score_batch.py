import json
import pandas as pd
from src.common import read_csv, PROCESSED


def decide(score, critical_fail_rate, ambiguity_rate):
    if score >= 90 and critical_fail_rate <= 0.02 and ambiguity_rate <= 0.03:
        return 'DELIVER'
    if score >= 80 and critical_fail_rate <= 0.05:
        return 'DELIVER_WITH_CAVEATS'
    if score >= 65:
        return 'REWORK'
    return 'REJECT_BATCH'


def main():
    tasks = read_csv('tasks.csv')
    sql_scores = pd.read_csv(PROCESSED / 'sql_scores.csv')
    reviews = read_csv('human_reviews.csv')
    batch_id = tasks['batch_id'].iloc[0]

    avg_sql_score = float(sql_scores['final_sql_score'].mean())
    result_match_rate = float(sql_scores['result_match'].mean())
    parse_valid_rate = float(sql_scores['parse_valid'].mean())
    execution_valid_rate = float(sql_scores['execution_valid'].mean())
    critical_fail_rate = float((sql_scores['final_sql_score'] < 50).mean())
    ambiguity_rate = float(tasks['ambiguity_flag'].astype(str).str.lower().eq('true').mean())
    human_correctness = float(pd.to_numeric(reviews['correctness_score'], errors='coerce').mean() / 5.0)

    batch_score = round((0.65 * avg_sql_score) + (0.20 * human_correctness * 100) + (0.15 * (1 - ambiguity_rate) * 100), 2)
    decision = decide(batch_score, critical_fail_rate, ambiguity_rate)

    payload = {
        'batch_id': batch_id,
        'task_count': int(len(tasks)),
        'batch_score': batch_score,
        'delivery_decision': decision,
        'avg_sql_score': round(avg_sql_score, 2),
        'parse_valid_rate': round(parse_valid_rate, 4),
        'execution_valid_rate': round(execution_valid_rate, 4),
        'result_match_rate': round(result_match_rate, 4),
        'critical_fail_rate': round(critical_fail_rate, 4),
        'ambiguity_rate': round(ambiguity_rate, 4),
        'human_correctness_avg': round(human_correctness, 4),
    }
    out = PROCESSED / 'batch_score.json'
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(f'Wrote {out}')

if __name__ == '__main__':
    main()
