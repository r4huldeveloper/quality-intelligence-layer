import json
import pandas as pd
from datetime import date
from src.common import PROCESSED, REPORTS


def main():
    batch = json.loads((PROCESSED / 'batch_score.json').read_text(encoding='utf-8'))
    sql_scores = pd.read_csv(PROCESSED / 'sql_scores.csv')
    rework = pd.read_csv(PROCESSED / 'rework_queue.csv') if (PROCESSED / 'rework_queue.csv').exists() else pd.DataFrame()
    reviewer = pd.read_csv(PROCESSED / 'reviewer_quality.csv') if (PROCESSED / 'reviewer_quality.csv').exists() else pd.DataFrame()

    error_counts = {}
    for codes in sql_scores['error_codes'].fillna(''):
        for c in str(codes).split(';'):
            if c:
                error_counts[c] = error_counts.get(c, 0) + 1

    lines = []
    lines.append(f"# Client Quality Report - {batch['batch_id']}")
    lines.append('')
    lines.append(f"Generated: {date.today().isoformat()}")
    lines.append('')
    lines.append('## Executive Summary')
    lines.append(f"Overall quality score: **{batch['batch_score']}/100**")
    lines.append(f"Delivery recommendation: **{batch['delivery_decision']}**")
    lines.append(f"Tasks evaluated: **{batch['task_count']}**")
    lines.append('')
    lines.append('## Key Metrics')
    for k in ['parse_valid_rate','execution_valid_rate','result_match_rate','critical_fail_rate','ambiguity_rate','avg_sql_score']:
        lines.append(f"- {k}: {batch[k]}")
    lines.append('')
    lines.append('## Top Error Categories')
    if error_counts:
        for code, count in sorted(error_counts.items(), key=lambda x: -x[1]):
            lines.append(f"- {code}: {count}")
    else:
        lines.append('- No SQL error codes detected.')
    lines.append('')
    lines.append('## Rework Queue Summary')
    if len(rework):
        lines.append(f"{len(rework)} tasks should be reviewed or reworked before delivery.")
        for _, r in rework.iterrows():
            lines.append(f"- {r['task_id']} [{r['severity']}]: {r['reason']} - {r['suggested_action']}")
    else:
        lines.append('No rework items generated.')
    lines.append('')
    lines.append('## Reviewer Quality Summary')
    if len(reviewer):
        for _, r in reviewer.iterrows():
            lines.append(f"- {r['reviewer_id']}: reliability={r['reviewer_reliability_score']}, agreement={round(r['agreement_with_auto'], 3)}, reviews={int(r['review_count'])}")
    else:
        lines.append('No reviewer-quality metrics available.')
    lines.append('')
    lines.append('## Limitations')
    lines.append('- This report is a delivery-readiness indicator, not absolute truth.')
    lines.append('- Gold labels must be periodically audited.')
    lines.append('- Result matching may need task-specific tolerance rules for production.')
    lines.append('- Human adjudication is required for ambiguous or business-context-heavy tasks.')

    out = REPORTS / f"{batch['batch_id']}_quality_report.md"
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'Wrote {out}')

if __name__ == '__main__':
    main()
