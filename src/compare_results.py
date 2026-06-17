import pandas as pd
import hashlib

NULL_TOKEN = '__NULL__'

def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    if df is None:
        return pd.DataFrame()
    out = df.copy()
    out.columns = [str(c).strip().lower() for c in out.columns]
    for col in out.columns:
        if pd.api.types.is_float_dtype(out[col]):
            out[col] = out[col].round(6)
    out = out.fillna(NULL_TOKEN)
    # Convert to strings for stable comparison across int/float/object variations.
    out = out.astype(str)
    if list(out.columns):
        out = out.sort_values(by=list(out.columns)).reset_index(drop=True)
    return out

def result_hash(df: pd.DataFrame) -> str:
    norm = normalize_df(df)
    payload = norm.to_csv(index=False).encode('utf-8')
    return hashlib.sha256(payload).hexdigest()

def compare_dataframes(gold_df: pd.DataFrame, pred_df: pd.DataFrame) -> dict:
    g = normalize_df(gold_df)
    p = normalize_df(pred_df)
    column_match = list(g.columns) == list(p.columns)
    row_count_match = len(g) == len(p)
    exact_match = column_match and row_count_match and g.equals(p)
    # Simple similarity: matching cells over max cell count when shapes are comparable.
    if g.shape == p.shape and g.shape[0] * g.shape[1] > 0:
        similarity = float((g.values == p.values).sum()) / float(g.shape[0] * g.shape[1])
    elif g.empty and p.empty:
        similarity = 1.0
    else:
        similarity = 0.0
    return {
        'column_match': column_match,
        'row_count_match': row_count_match,
        'result_match': exact_match,
        'result_similarity_score': round(similarity, 4),
        'gold_hash': result_hash(g),
        'pred_hash': result_hash(p),
    }
