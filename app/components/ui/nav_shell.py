"""Sidebar branding and batch context."""

from __future__ import annotations

import html

from components.theme import icon, render_html


def render_nav_brand() -> None:
    render_html(
        '<div class="nav-brand">'
        f'<div class="brand-row"><span class="brand-mark">{icon("brand", 17)}</span>'
        "<h2>Quality Intelligence</h2></div>"
        "<p>Delivery-readiness command center</p></div>"
    )


def render_nav_context(batch_id: str, mtime: str | None) -> None:
    time_html = (
        f'<p class="ctx-value" style="font-size:0.75rem;font-weight:400;color:var(--text-muted);margin-top:6px">'
        f"Last run: {html.escape(mtime)}</p>"
        if mtime
        else ""
    )
    render_html(
        f'<div class="nav-context">'
        f'<p class="ctx-label">Active batch</p>'
        f'<p class="ctx-value">{html.escape(batch_id)}</p>'
        f"{time_html}</div>"
    )


def render_nav_hint() -> None:
    render_html(
        '<div class="nav-hint">Re-run <code>python run_quality_check.py</code> after CSV changes.</div>'
    )
