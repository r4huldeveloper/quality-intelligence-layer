from src.common import read_csv

REQUIRED = {
    'tasks.csv': ['task_id','batch_id','db_id','question','difficulty','ambiguity_flag','task_status'],
    'gold_sql.csv': ['gold_id','task_id','gold_sql','gold_review_status'],
    'model_outputs.csv': ['output_id','task_id','model_name','run_id','predicted_sql'],
    'human_reviews.csv': ['review_id','task_id','output_id','reviewer_id','verdict','correctness_score','severity'],
    'reviewers.csv': ['reviewer_id','reviewer_name','role','calibration_score','active'],
}

def validate_all() -> None:
    for file_name, cols in REQUIRED.items():
        df = read_csv(file_name)
        missing = [c for c in cols if c not in df.columns]
        if missing:
            raise ValueError(f'{file_name} missing required columns: {missing}')
    print('Input validation passed.')

if __name__ == '__main__':
    validate_all()
