import pandas as pd
from src.common import read_csv, write_csv, PROCESSED


def main():
    reviews = read_csv('human_reviews.csv')
    scores = pd.read_csv(PROCESSED / 'sql_scores.csv')
    reviewers = read_csv('reviewers.csv')
    df = reviews.merge(scores[['output_id','result_match','final_sql_score']], on='output_id', how='left')
    df['human_pass'] = df['verdict'].str.lower().eq('pass')
    df['auto_pass'] = df['result_match'].fillna(False).astype(bool)
    df['matches_auto'] = df['human_pass'] == df['auto_pass']
    df['false_pass'] = df['human_pass'] & (~df['auto_pass'])
    df['false_fail'] = (~df['human_pass']) & df['auto_pass']

    agg = df.groupby('reviewer_id').agg(
        review_count=('review_id','count'),
        agreement_with_auto=('matches_auto','mean'),
        false_pass_rate=('false_pass','mean'),
        false_fail_rate=('false_fail','mean'),
        avg_confidence=('reviewer_confidence','mean'),
        avg_correctness_given=('correctness_score','mean'),
    ).reset_index()
    agg = agg.merge(reviewers, on='reviewer_id', how='left')
    agg['reviewer_reliability_score'] = (
        0.45 * agg['agreement_with_auto'] +
        0.20 * (1 - agg['false_pass_rate']) +
        0.15 * (1 - agg['false_fail_rate']) +
        0.20 * agg['calibration_score'].astype(float)
    ).round(4)
    write_csv(agg, 'reviewer_quality.csv')
    print('Wrote data/processed/reviewer_quality.csv')

if __name__ == '__main__':
    main()
