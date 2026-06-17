import sqlite3
import time
import pandas as pd
from src.common import DB_PATH
from src.safety import is_read_only_sql

class SQLResult(dict):
    pass

def run_sql(sql: str, db_path=DB_PATH, max_rows: int = 10000) -> SQLResult:
    if not is_read_only_sql(sql):
        return SQLResult(ok=False, df=None, error='Unsafe or non-read-only SQL', execution_ms=0)
    start = time.time()
    try:
        with sqlite3.connect(db_path) as conn:
            df = pd.read_sql_query(sql, conn)
        if len(df) > max_rows:
            df = df.head(max_rows)
        elapsed = int((time.time() - start) * 1000)
        return SQLResult(ok=True, df=df, error='', execution_ms=elapsed)
    except Exception as e:
        elapsed = int((time.time() - start) * 1000)
        return SQLResult(ok=False, df=None, error=str(e), execution_ms=elapsed)
