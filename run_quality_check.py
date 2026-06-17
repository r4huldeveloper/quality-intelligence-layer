from src.validate_inputs import validate_all
from src.score_sql import main as score_sql
from src.reviewer_quality import main as reviewer_quality
from src.score_batch import main as score_batch
from src.generate_rework_queue import main as generate_rework_queue
from src.generate_report import main as generate_report

if __name__ == '__main__':
    validate_all()
    score_sql()
    reviewer_quality()
    score_batch()
    generate_rework_queue()
    generate_report()
    print('\nDone. Check data/processed/ and reports/output/.')
