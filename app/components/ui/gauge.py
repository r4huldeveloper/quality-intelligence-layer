"""SVG score ring gauge."""

from __future__ import annotations

import html

from components.theme import render_html


def score_gauge_html(score: float, max_score: float = 100.0, label: str = "Batch Quality") -> str:
    pct = max(0, min(100, (score / max_score) * 100))
    radius = 60
    circumference = round(2 * 3.14159 * radius, 2)
    offset = round(circumference - (pct / 100) * circumference, 2)
    display = f"{score:.1f}"

    return (
        f'<div class="card gauge-wrap">'
        f'<p class="stat-label" style="align-self:flex-start;margin-bottom:0">Batch Quality Score</p>'
        f'<svg class="gauge-svg" width="168" height="168" viewBox="0 0 168 168">'
        f'<defs><linearGradient id="gaugeGradient" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" style="stop-color:#6366f1"/>'
        f'<stop offset="100%" style="stop-color:#a855f7"/>'
        f"</linearGradient></defs>"
        f'<circle class="gauge-ring-bg" cx="84" cy="84" r="{radius}" fill="none" stroke-width="12"/>'
        f'<circle class="gauge-ring-fill" cx="84" cy="84" r="{radius}" fill="none"'
        f' stroke="url(#gaugeGradient)" stroke-width="12" stroke-linecap="round"'
        f' stroke-dasharray="{circumference}"'
        f' style="--gauge-circ:{circumference};--gauge-offset:{offset}"'
        f' transform="rotate(-90 84 84)"/>'
        f'<text x="84" y="82" text-anchor="middle" font-size="38" font-weight="700"'
        f' font-family="Space Grotesk, sans-serif" fill="#f6f7f9">{display}</text>'
        f'<text x="84" y="104" text-anchor="middle" font-size="12" font-weight="600"'
        f' letter-spacing="1" fill="#7d828f">OUT OF {max_score:.0f}</text>'
        f"</svg>"
        f'<p class="stat-sub" style="margin-top:0">{html.escape(label)} readiness index</p></div>'
    )


def render_score_gauge(score: float, max_score: float = 100.0, label: str = "Batch Quality") -> None:
    render_html(score_gauge_html(score, max_score, label))
