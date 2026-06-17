"""Tasks — split-pane explorer."""

from __future__ import annotations

import html

import pandas as pd
import streamlit as st

from components.formatters import fmt_score, truncate
from components.theme import badge, code_panel, page_header, render_html, stepper_html


def _bool_val(val) -> bool:
    if isinstance(val, bool):
        return val
    return str(val).lower() in ("true", "1", "yes")


def _task_radio_label(row) -> str:
    score = fmt_score(float(row.get("final_sql_score", 0)))
    status = "Pass" if _bool_val(row.get("result_match", False)) else "Fail"
    return f"{row['task_id']} · {score} · {status} — {truncate(str(row['question']), 32)}"


def render_tasks(data: dict) -> None:
    task_detail = data["task_detail"]
    reviews = data["reviews"]

    page_header(
        "Task Inspector",
        "Task Explorer",
        "Drill into any task to review its quality pipeline, SQL, and human reviews.",
        chips=[("Tasks", str(len(task_detail)))] if not task_detail.empty else None,
    )

    if task_detail.empty:
        st.warning("No task data available.")
        return

    col_list, col_detail = st.columns([1, 2.2])

    with col_list:
        labels_map = {r["task_id"]: _task_radio_label(r) for _, r in task_detail.iterrows()}
        task_ids = list(labels_map.keys())
        task_id = st.radio(
            "Tasks",
            task_ids,
            format_func=lambda tid: labels_map[tid],
            key="task_radio",
            label_visibility="collapsed",
        )

    row = task_detail[task_detail["task_id"] == task_id].iloc[0]
    task_reviews = reviews[reviews["task_id"] == task_id]

    with col_detail:
        ambig = _bool_val(row.get("ambiguity_flag", False))
        render_html(
            f'<div class="task-detail-panel">'
            f'<p class="section-title">Question</p>'
            f'<p class="detail-question">{html.escape(str(row["question"]))}</p>'
            f'<div class="meta-badges">'
            f'{badge(str(row.get("difficulty", "—")), "neutral")}'
            f'{badge(str(row.get("domain") or "general"), "neutral")}'
            f'{badge("Ambiguous" if ambig else "Clear", "p2" if ambig else "neutral")}'
            f"</div></div>"
        )

        ambig_reason = row.get("ambiguity_reason")
        if ambig and pd.notna(ambig_reason) and str(ambig_reason).strip():
            render_html(
                f'<div class="card card-compact"><p class="stat-sub">'
                f"<strong>Ambiguity:</strong> {html.escape(str(ambig_reason))}</p></div>"
            )

        steps = [
            ("Safety", _bool_val(row.get("safety_valid", False))),
            ("Parse", _bool_val(row.get("parse_valid", False))),
            ("Execute", _bool_val(row.get("execution_valid", False))),
            ("Match", _bool_val(row.get("result_match", False))),
        ]
        render_html(stepper_html(steps))

        err = str(row.get("error_codes") or "").strip()
        render_html(
            f'<div class="card card-compact" style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">'
            f'<span><p class="stat-label">SQL Score</p>'
            f'<p class="stat-value">{fmt_score(float(row.get("final_sql_score", 0)))}</p></span>'
            f'{badge(err if err else "No errors", "error" if err else "neutral")}'
            f"</div>"
        )

        exec_err = row.get("execution_error")
        if pd.notna(exec_err) and str(exec_err).strip():
            render_html(code_panel("Execution error", str(exec_err)))

        sql_col_gold, sql_col_model = st.columns(2)
        with sql_col_gold:
            render_html(code_panel("Gold SQL", str(row.get("gold_sql", "—"))))
        with sql_col_model:
            render_html(code_panel("Model SQL", str(row.get("predicted_sql", "—"))))

        render_html('<p class="section-title">Human reviews</p>')
        if task_reviews.empty:
            render_html('<p class="stat-sub">No human reviews for this task.</p>')
        else:
            for _, rev in task_reviews.iterrows():
                render_html(
                    f'<div class="review-card">'
                    f'<strong>{html.escape(str(rev.get("reviewer_id", "—")))}</strong>'
                    f' · verdict <strong>{html.escape(str(rev.get("verdict", "—")))}</strong>'
                    f' · correctness <strong>{html.escape(str(rev.get("correctness_score", "—")))}/5</strong>'
                    f"<br>{html.escape(str(rev.get('comments', '')))}</div>"
                )
