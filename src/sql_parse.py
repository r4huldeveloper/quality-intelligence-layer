import re

try:
    import sqlglot
except Exception:
    sqlglot = None

TABLE_PATTERN = re.compile(r'\b(?:FROM|JOIN)\s+([a-zA-Z_][a-zA-Z0-9_]*)', re.IGNORECASE)
COLUMN_PATTERN = re.compile(r'\b([a-zA-Z_][a-zA-Z0-9_]*)(?:\s*\)|\s*,|\s+AS|\s*=|\s+FROM|\s+WHERE|\s+GROUP|\s+ORDER)', re.IGNORECASE)

def parse_valid(sql: str) -> bool:
    if not sql or not str(sql).strip():
        return False
    if sqlglot is None:
        # Lightweight fallback: good enough for MVP sanity check, not a full parser.
        return 'select' in sql.lower() and 'from' in sql.lower()
    try:
        sqlglot.parse_one(sql)
        return True
    except Exception:
        return False

def extract_tables(sql: str) -> set[str]:
    return {m.group(1).lower() for m in TABLE_PATTERN.finditer(sql or '')}

def extract_columns(sql: str) -> set[str]:
    # Simple MVP signal. Replace with sqlglot expression walking later.
    ignored = {'select','from','where','join','on','group','order','by','as','and','or','round','sum','avg','count','limit'}
    tokens = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', sql or '')
    return {t.lower() for t in tokens if t.lower() not in ignored and not t.isupper()}
