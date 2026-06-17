"""Rework — action queue with selectable rows."""

from __future__ import annotations

import html

import pandas as pd
import streamlit as st

from components.formatters import SEVERITY_ORDER, truncate
from components.theme import badge, code_panel, page_header, render_html, severity_badge


def render_rework(data: dict) -> None:
    rework = data["rework"].copy()
    scores = data["scores"]
    batch_id = data["batch"]["batch_id"]

    if rework.empty:
        page_header("Action Queue", "Rework Queue", "Tasks requiring remediation before client handoff.")
        render_html(
            '<div class="card"><p class="stat-value" style="font-size:1.1rem">All clear — no rework items.</p>'
            '<p class="stat-sub">Every task in this batch passed quality thresholds.</p></div>'
        )
        return

    exec_errors = scores[["task_id", "execution_error"]].drop_duplicates("task_id")
    rework = rework.merge(exec_errors, on="task_id", how="left")

    page_header(
        "Action Queue",
        "Rework Queue",
        "Prioritized remediation list, ranked by severity and score, before client handoff.",
        chips=[("Batch", batch_id), ("Items", str(len(rework)))],
    )

    sev_counts = rework["severity"].value_counts()
    chips = "".join(
        severity_badge(f"{sev} × {sev_counts[sev]}")
        for sev in sorted(sev_counts.index, key=lambda s: SEVERITY_ORDER.get(s, 9))
    )
    render_html(f'<div class="severity-chips">{chips}</div>')

    severities = sorted(rework["severity"].dropna().unique(), key=lambda s: SEVERITY_ORDER.get(s, 9))
    errors = sorted(rework["reason"].dropna().unique())

    c1, c2 = st.columns(2)
    with c1:
        sel_sev = st.multiselect("Severity", severities, default=severities, key="rework_sev")
    with c2:
        sel_err = st.multiselect("Error type", errors, default=errors, key="rework_err")

    filtered = rework[
        rework["severity"].isin(sel_sev) & rework["reason"].isin(sel_err)
    ].copy()
    filtered["_sort"] = filtered["severity"].map(SEVERITY_ORDER)
    filtered = filtered.sort_values(["_sort", "final_sql_score"]).reset_index(drop=True)

    task_options = filtered["task_id"].tolist()
    if not task_options:
        st.info("No items match the current filters.")
        return

    selected_task = st.selectbox(
        "Inspect task",
        task_options,
        format_func=lambda tid: _task_label(filtered, tid),
        key="rework_task_pick",
    )

    display = filtered[
        ["task_id", "question", "severity", "final_sql_score", "reason", "suggested_action"]
    ].copy()
    display["question"] = display["question"].apply(lambda q: truncate(q, 48))
    display.columns = ["Task", "Question", "Severity", "Score", "Error", "Action"]

    st.dataframe(
        display,
        width="stretch",
        hide_index=True,
        column_config={
            "Score": st.column_config.NumberColumn(format="%.1f"),
        },
    )

    row = filtered[filtered["task_id"] == selected_task].iloc[0]
    render_html('<p class="section-title" style="margin-top:24px">Task detail</p>')
    render_html(
        f'<div class="card">'
        f'<p class="detail-question">{html.escape(str(row["question"]))}</p>'
        f'<div class="meta-badges">'
        f'{severity_badge(str(row["severity"]))}'
        f'{badge(str(row["reason"]), "error")}'
        f'{badge(f"Score {row["final_sql_score"]}", "neutral")}'
        f"</div>"
        f'<p class="stat-sub"><strong>Action:</strong> {html.escape(str(row["suggested_action"]))}</p>'
        f"</div>"
    )
    exec_err = row.get("execution_error")
    if pd.notna(exec_err) and str(exec_err).strip():
        render_html(code_panel("Execution error", str(exec_err)))


def _task_label(filtered, task_id: str) -> str:
    row = filtered[filtered["task_id"] == task_id].iloc[0]
    return f"{task_id} · {row['severity']} · score {row['final_sql_score']}"
