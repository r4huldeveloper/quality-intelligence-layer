"""Connected quality pipeline visualization."""

from __future__ import annotations

import html

from components.theme import icon, render_html


def pipeline_html(steps: list[tuple[str, float, int, int]]) -> str:
    """Each step: (name, rate, count, total)."""
    parts = []
    for i, (name, rate, count, total) in enumerate(steps):
        if total and rate >= 0.99:
            state, glyph = "pass", icon("check", 18)
        elif rate < 0.5:
            state, glyph = "fail", icon("x", 18)
        else:
            state, glyph = "warn", icon("dot", 18)
        pct = round(rate * 100)
        parts.append(
            f'<div class="pipeline-step {state}">'
            f'<span class="step-icon">{glyph}</span>'
            f'<span class="step-name">{html.escape(name)}</span>'
            f'<span class="step-pct">{pct}%</span>'
            f'<span class="step-stat">{count}/{total} tasks</span></div>'
        )
        if i < len(steps) - 1:
            parts.append(f'<div class="pipeline-connector">{icon("arrow", 16)}</div>')
    return f'<div class="pipeline">{"".join(parts)}</div>'


def render_pipeline(steps: list[tuple[str, float, int, int]], title: str = "Quality Pipeline") -> None:
    block = (
        f'<div class="card">'
        f'<p class="section-title">{html.escape(title)}</p>'
        f"{pipeline_html(steps)}</div>"
    )
    render_html(block)
