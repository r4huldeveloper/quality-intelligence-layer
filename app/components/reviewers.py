"""Reviewers — profile grid."""

from __future__ import annotations

import html

import streamlit as st

from components.formatters import fmt_pct
from components.theme import page_header, render_html


def render_reviewers(data: dict) -> None:
    reviewers = data["reviewers"]

    page_header(
        "Quality Assurance",
        "Reviewer Performance",
        "Reviewer reliability and calibration against the automated SQL scorer.",
        chips=[("Reviewers", str(len(reviewers)))] if not reviewers.empty else None,
    )

    render_html(
        '<div class="card card-compact" style="margin-bottom:16px">'
        '<p class="stat-sub" style="margin:0">'
        "Agreement reflects alignment with the <em>automated SQL scorer</em> — "
        "use for coaching, not delivery blocking.</p></div>"
    )

    if reviewers.empty:
        st.warning("No reviewer quality data.")
        return

    sorted_rv = reviewers.sort_values("reviewer_reliability_score", ascending=False)
    cards = ['<div class="reviewer-grid">']
    for _, row in sorted_rv.iterrows():
        rid = str(row.get("reviewer_id", "?"))
        initial = rid.replace("REV_", "")[:1] or "?"
        agreement = float(row.get("agreement_with_auto", 0))
        reliability = float(row.get("reviewer_reliability_score", 0))
        count = int(row.get("review_count", 0))
        cal = row.get("calibration_score", "—")
        agr_pct = round(agreement * 100)
        cards.append(
            f'<div class="reviewer-card">'
            f'<div class="reviewer-avatar">{html.escape(initial)}</div>'
            f'<p class="reviewer-name">{html.escape(rid)}</p>'
            f"<p class=\"reviewer-stat\">Reviews <strong>{count}</strong></p>"
            f"<p class=\"reviewer-stat\">Agreement <strong>{fmt_pct(agreement)}</strong></p>"
            f'<div class="agreement-bar">'
            f'<div class="agreement-fill agreement-fill-animate" style="width:{agr_pct}%"></div>'
            f"</div>"
            f'<p class="reviewer-stat" style="margin-top:8px">Reliability <strong>{reliability:.2f}</strong></p>'
            f"<p class=\"reviewer-stat\">Calibration <strong>{html.escape(str(cal))}</strong></p>"
            f"</div>"
        )
    cards.append("</div>")
    render_html("".join(cards))

    with st.expander("Detailed metrics table", expanded=False):
        table = reviewers.copy()
        for col in ("agreement_with_auto", "false_pass_rate", "false_fail_rate"):
            if col in table.columns:
                table[col] = table[col].apply(lambda x: fmt_pct(float(x)))
        if "reviewer_reliability_score" in table.columns:
            table["reviewer_reliability_score"] = table["reviewer_reliability_score"].apply(
                lambda x: f"{float(x):.2f}"
            )
        show_cols = [
            c
            for c in [
                "reviewer_id", "review_count", "agreement_with_auto",
                "false_pass_rate", "false_fail_rate",
                "reviewer_reliability_score", "calibration_score",
            ]
            if c in table.columns
        ]
        st.dataframe(table[show_cols], width="stretch", hide_index=True)
