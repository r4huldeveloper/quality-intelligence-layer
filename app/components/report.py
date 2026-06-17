"""Report — document view."""

from __future__ import annotations

import html

import streamlit as st

from components.theme import page_header, render_html


def render_report(data: dict) -> None:
    report_text = data.get("report_text", "")
    report_path = data.get("report_path", "")
    batch_id = data["batch"]["batch_id"]

    page_header(
        "Deliverable",
        "Client Report",
        "Client-ready quality summary generated from this batch.",
        chips=[("Batch", batch_id)],
    )

    if not report_text:
        render_html(
            f'<div class="card">'
            f'<p class="stat-value" style="font-size:1rem">Report not found</p>'
            f'<p class="stat-sub">Expected at <code>{html.escape(report_path)}</code>. '
            f"Run <code>python run_quality_check.py</code> to generate.</p></div>"
        )
        return

    render_html(
        f'<div class="card card-compact" style="margin-bottom:16px">'
        f'<p class="stat-sub" style="margin:0">'
        f"Client-ready export · <strong>{html.escape(batch_id)}</strong> "
        f"· File: <code>reports/output/{html.escape(batch_id)}_quality_report.md</code>"
        f"</p></div>"
    )
    with st.container(border=True):
        st.markdown(report_text)
