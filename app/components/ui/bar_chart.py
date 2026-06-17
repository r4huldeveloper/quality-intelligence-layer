"""Horizontal bar chart."""

from __future__ import annotations

import html

from components.theme import render_html


def bar_chart_html(counts: dict[str, int]) -> str:
    if not counts:
        return '<p class="stat-sub">No errors detected.</p>'
    max_val = max(counts.values())
    rows = []
    for i, (code, count) in enumerate(counts.items()):
        width = round((count / max_val) * 100) if max_val else 0
        delay = i * 80
        rows.append(
            f'<div class="bar-row">'
            f'<span class="bar-label">{html.escape(code)}</span>'
            f'<div class="bar-track">'
            f'<div class="bar-fill bar-fill-animate" style="width:{width}%;--bar-delay:{delay}ms"></div>'
            f"</div>"
            f'<span class="bar-count">{count}</span></div>'
        )
    return f'<div class="chart-bars">{"".join(rows)}</div>'


def render_bar_chart(counts: dict[str, int], title: str = "Error Breakdown") -> None:
    block = (
        f'<div class="card">'
        f'<p class="section-title">{html.escape(title)}</p>'
        f"{bar_chart_html(counts)}</div>"
    )
    render_html(block)
