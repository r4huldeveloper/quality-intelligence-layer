from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
PROCESSED = ROOT / 'data' / 'processed'
REPORTS = ROOT / 'reports' / 'output'
DB_PATH = ROOT / 'data' / 'db_snapshots' / 'sample_enterprise.sqlite'

PROCESSED.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)

def read_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(RAW / name).fillna('')

def write_csv(df: pd.DataFrame, name: str) -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED / name, index=False)
