"""Load processed and raw data for the Streamlit dashboard."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports" / "output"
BATCH_FILE = PROCESSED / "batch_score.json"


def batch_file_exists() -> bool:
    return BATCH_FILE.exists()


def batch_file_mtime() -> str | None:
    if not BATCH_FILE.exists():
        return None
    ts = datetime.fromtimestamp(BATCH_FILE.stat().st_mtime)
    return ts.strftime("%Y-%m-%d %H:%M")


def batch_file_mtime_ts() -> float | None:
    if not BATCH_FILE.exists():
        return None
    return BATCH_FILE.stat().st_mtime


def clear_dashboard_cache() -> None:
    load_all.clear()
    st.session_state.pop("dashboard_data", None)
    st.session_state.pop("data_mtime", None)


def _read_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path).fillna("")


@st.cache_data(show_spinner=False)
def load_all() -> dict:
    batch = json.loads(BATCH_FILE.read_text(encoding="utf-8"))

    scores = _read_csv(PROCESSED / "sql_scores.csv")
    rework = _read_csv(PROCESSED / "rework_queue.csv")
    reviewers = _read_csv(PROCESSED / "reviewer_quality.csv")

    tasks = _read_csv(RAW / "tasks.csv")
    gold = _read_csv(RAW / "gold_sql.csv")
    outputs = _read_csv(RAW / "model_outputs.csv")
    reviews = _read_csv(RAW / "human_reviews.csv")

    task_detail = tasks.merge(gold, on="task_id", how="left")
    task_detail = task_detail.merge(outputs, on="task_id", how="left")
    task_detail = task_detail.merge(scores, on=["task_id", "output_id"], how="left")

    report_path = REPORTS / f"{batch['batch_id']}_quality_report.md"
    report_text = report_path.read_text(encoding="utf-8") if report_path.exists() else ""

    return {
        "batch": batch,
        "scores": scores,
        "rework": rework,
        "reviewers": reviewers,
        "tasks": tasks,
        "gold": gold,
        "outputs": outputs,
        "reviews": reviews,
        "task_detail": task_detail,
        "report_text": report_text,
        "report_path": str(report_path),
    }
