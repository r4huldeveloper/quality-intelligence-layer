"""Overview — command center."""

from __future__ import annotations

from components.formatters import (
    count_from_rate,
    error_code_counts,
    fmt_human_correctness,
    fmt_pct,
    fmt_score,
)
from components.theme import decision_badge, insight_strip, page_header, render_html
from components.ui.bar_chart import bar_chart_html
from components.ui.funnel import pipeline_html
from components.ui.gauge import score_gauge_html
from components.ui.stat_card import stat_card_html


def render_overview(data: dict) -> None:
    batch = data["batch"]
    scores = data["scores"]
    rework = data["rework"]
    total = int(batch["task_count"])

    parse_n = count_from_rate(batch["parse_valid_rate"], total)
    exec_n = count_from_rate(batch["execution_valid_rate"], total)
    match_n = count_from_rate(batch["result_match_rate"], total)
    ambig_n = count_from_rate(batch["ambiguity_rate"], total)
    rework_n = len(rework) if not rework.empty else 0

    page_header(
        "Executive Summary",
        "Batch Quality Overview",
        "Delivery-readiness signal, pipeline health, and outstanding rework at a glance.",
        chips=[
            ("Batch", batch["batch_id"]),
            ("Tasks", str(total)),
            ("Decision", decision_badge(batch["delivery_decision"])),
        ],
    )

    rework_sub = f"task{'s' if rework_n != 1 else ''} need rework before delivery"
    avg_score = float(batch["avg_sql_score"])
    score_tone = "success" if avg_score >= 85 else "warning" if avg_score >= 70 else "danger"

    render_html(
        f'<div class="bento-hero">'
        f'{score_gauge_html(batch["batch_score"])}'
        f'<div class="card anim-delay-2" style="display:flex;flex-direction:column;justify-content:center;gap:14px">'
        f'<p class="stat-label" style="margin:0">Delivery Decision</p>'
        f'<div><span class="badge badge-lg badge-{_decision_variant(batch["delivery_decision"])}">'
        f'{batch["delivery_decision"].replace("_", " ")}</span></div>'
        f'<p class="stat-sub" style="margin:0">Automated readiness signal for client handoff. '
        f"Reflects parse, execution, and result-match health across the batch.</p></div>"
        f'{stat_card_html("Action Required", str(rework_n), rework_sub, icon_name="rework", tone="danger" if rework_n else "success", urgent=rework_n > 0)}'
        f"</div>"
    )

    pipeline_steps = [
        ("Parse", batch["parse_valid_rate"], parse_n, total),
        ("Execute", batch["execution_valid_rate"], exec_n, total),
        ("Match", batch["result_match_rate"], match_n, total),
    ]
    render_html(
        f'<div class="card">'
        f'<p class="section-title">Quality Pipeline</p>'
        f"{pipeline_html(pipeline_steps)}</div>"
    )

    errors = error_code_counts(scores)
    render_html(
        f'<div class="bento-2col">'
        f'<div class="card">'
        f'<p class="section-title">Error Breakdown</p>'
        f"{bar_chart_html(errors)}</div>"
        f'<div class="bento-stats-stack">'
        f'{stat_card_html("Avg SQL Score", fmt_score(avg_score), "Mean automated SQL score", icon_name="score", tone=score_tone)}'
        f'{stat_card_html("Human Correctness", fmt_human_correctness(batch["human_correctness_avg"]), "Reviewer-rated correctness", icon_name="human")}'
        f'{stat_card_html("Ambiguity", fmt_pct(batch["ambiguity_rate"], ambig_n, total), "Tasks flagged ambiguous", icon_name="ambiguity", tone="warning" if batch["ambiguity_rate"] > 0.15 else "")}'
        f"</div></div>"
    )

    crit = fmt_pct(batch["critical_fail_rate"])
    top_err = ""
    if errors:
        top_err = " · ".join(f"{c}: {n}" for c, n in list(errors.items())[:2])
    insight_strip([
        f"<strong>Critical fail rate:</strong> {crit} (target ≤ 2%)",
        f"<strong>Top errors:</strong> {top_err}" if top_err else "<strong>Status:</strong> No SQL errors",
        f"<strong>Batch:</strong> {batch['batch_id']} · {total} tasks",
    ])


def _decision_variant(decision: str) -> str:
    from components.formatters import DECISION_VARIANT

    return DECISION_VARIANT.get(decision, "neutral")
