"""Unified KPI stat cards."""

from __future__ import annotations

import html

from components.theme import icon, render_html


def stat_card_html(
    label: str,
    value: str,
    sub: str = "",
    *,
    icon_name: str | None = None,
    tone: str = "",
    delta: str | None = None,
    delta_dir: str = "flat",
    urgent: bool = False,
) -> str:
    tone_cls = f" tone-{tone}" if tone else ""
    urgent_cls = " card-urgent" if urgent else ""

    icon_html = f'<span class="kpi-icon">{icon(icon_name)}</span>' if icon_name else ""
    label_html = f'<span class="kpi-label">{html.escape(label)}</span>'
    head = f'<div class="kpi-head">{icon_html}{label_html}</div>'

    delta_html = ""
    if delta:
        delta_html = f'<span class="kpi-delta {html.escape(delta_dir)}">{html.escape(delta)}</span>'

    sub_html = f'<p class="kpi-sub">{html.escape(sub)}</p>' if sub else ""

    return (
        f'<div class="card kpi{tone_cls}{urgent_cls}">'
        f"{head}"
        f'<div class="kpi-value">{html.escape(value)}</div>'
        f"{delta_html}{sub_html}</div>"
    )


def render_stat_card(label: str, value: str, sub: str = "", **kwargs) -> None:
    render_html(stat_card_html(label, value, sub, **kwargs))
