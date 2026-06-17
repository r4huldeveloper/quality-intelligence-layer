import re

DANGEROUS = [
    'DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'TRUNCATE',
    'CREATE', 'MERGE', 'CALL', 'EXEC', 'ATTACH', 'DETACH', 'PRAGMA'
]

def is_read_only_sql(sql: str) -> bool:
    if not isinstance(sql, str) or not sql.strip():
        return False
    compact = re.sub(r'\s+', ' ', sql.strip()).upper()
    if not (compact.startswith('SELECT') or compact.startswith('WITH')):
        return False
    return not any(re.search(rf'\b{word}\b', compact) for word in DANGEROUS)

def safety_errors(sql: str) -> list[str]:
    return [] if is_read_only_sql(sql) else ['SQL_UNSAFE']
