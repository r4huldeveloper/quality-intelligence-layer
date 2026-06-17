"""Theme injection and HTML helpers."""

from __future__ import annotations

import html
import re
from pathlib import Path

import streamlit as st

from components.formatters import DECISION_VARIANT, SEVERITY_VARIANT

STYLES_DIR = Path(__file__).resolve().parents[1] / "styles"


def compact_html(block: str) -> str:
    """Collapse whitespace between tags so Streamlit markdown stays in HTML mode."""
    return re.sub(r">\s+<", "><", block.strip())


def inject_theme() -> None:
    bundles = ["tokens.css", "layout.css", "components.css", "motion.css"]
    css = "\n".join((STYLES_DIR / name).read_text(encoding="utf-8") for name in bundles)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def render_html(block: str) -> None:
    st.markdown(compact_html(block), unsafe_allow_html=True)


# Inline stroke icons (lucide-style, 24x24, currentColor).
_ICON_PATHS = {
    "quality": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6l7-3z"/><path d="M9 12l2 2 4-4"/>',
    "decision": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V4s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="4"/>',
    "rework": '<path d="M14.7 6.3a4 4 0 0 0-5.6 5.6l-6.4 6.4 2 2 6.4-6.4a4 4 0 0 0 5.6-5.6l-2.5 2.5-2-2 2.5-2.5z"/>',
    "score": '<path d="M3 3v18h18"/><path d="M7 14l3-3 3 3 5-6"/>',
    "human": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "ambiguity": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12" y2="17"/>',
    "error": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12" y2="17"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>',
    "dot": '<circle cx="12" cy="12" r="4"/>',
    "arrow": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
    "brand": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/>',
    "reviewers": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m16 11 2 2 4-4"/>',
    "report": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/>',
    "pipeline": '<circle cx="5" cy="6" r="3"/><circle cx="19" cy="18" r="3"/><path d="M5 9v3a3 3 0 0 0 3 3h5a3 3 0 0 1 3 3"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/>',
}


def icon(name: str, size: int = 20) -> str:
    inner = _ICON_PATHS.get(name, _ICON_PATHS["dot"])
    return (
        f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" '
        f'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        f'stroke-linejoin="round">{inner}</svg>'
    )


def page_header(
    eyebrow: str,
    title: str,
    subtitle: str = "",
    chips: list[tuple[str, str]] | None = None,
) -> None:
    sub_html = f'<p class="ph-sub">{html.escape(subtitle)}</p>' if subtitle else ""
    meta_html = ""
    if chips:
        chip_items = "".join(
            f'<div class="ph-chip"><span class="chip-label">{html.escape(lbl)}</span>'
            f'<span class="chip-value">{val}</span></div>'
            for lbl, val in chips
        )
        meta_html = f'<div class="ph-meta">{chip_items}</div>'
    render_html(
        f'<div class="page-header"><div class="ph-titles">'
        f'<span class="ph-eyebrow">{html.escape(eyebrow)}</span>'
        f"<h1>{html.escape(title)}</h1>{sub_html}</div>"
        f"{meta_html}</div>"
    )


def badge(label: str, variant: str) -> str:
    safe = html.escape(str(label))
    return f'<span class="badge badge-{variant}">{safe}</span>'


def decision_badge(decision: str) -> str:
    variant = DECISION_VARIANT.get(decision, "neutral")
    return badge(decision.replace("_", " "), variant)


def severity_badge(severity: str) -> str:
    variant = SEVERITY_VARIANT.get(severity, "p3")
    return badge(severity, variant)


def stepper_html(steps: list[tuple[str, bool]]) -> str:
    items = []
    for name, passed in steps:
        state = "pass" if passed else "fail"
        glyph = icon("check", 16) if passed else icon("x", 16)
        items.append(
            f'<div class="step {state}">'
            f'<span class="step-icon">{glyph}</span>'
            f"{html.escape(name)}</div>"
        )
    return f'<div class="stepper">{"".join(items)}</div>'


def code_panel(title: str, code: str) -> str:
    safe_code = html.escape(str(code) or "—")
    safe_title = html.escape(title)
    return (
        f'<div class="code-panel">'
        f'<div class="code-panel-header">{safe_title}</div>'
        f"<pre>{safe_code}</pre></div>"
    )


def insight_strip(items: list[str]) -> None:
    inner = "".join(f'<span class="insight-item">{item}</span>' for item in items)
    render_html(f'<div class="insight-strip">{inner}</div>')
