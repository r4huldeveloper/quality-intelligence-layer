"""Formatting helpers for dashboard display."""

from __future__ import annotations

SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}

DECISION_VARIANT = {
    "DELIVER": "deliver",
    "DELIVER_WITH_CAVEATS": "caveats",
    "REWORK": "rework",
    "REJECT_BATCH": "reject",
}

SEVERITY_VARIANT = {
    "P0": "p0",
    "P1": "p1",
    "P2": "p2",
    "P3": "p3",
}


def fmt_pct(rate: float, count: int | None = None, total: int | None = None) -> str:
    text = f"{rate:.0%}"
    if count is not None and total is not None:
        text = f"{text} ({count}/{total})"
    return text


def fmt_score(x: float) -> str:
    return f"{x:.1f}"


def fmt_human_correctness(avg: float) -> str:
    return f"{avg * 5:.1f} / 5"


def truncate(text: str, max_len: int = 60) -> str:
    text = str(text)
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "…"


def count_from_rate(rate: float, total: int) -> int:
    return round(rate * total)


def error_code_counts(scores) -> dict[str, int]:
    counts: dict[str, int] = {}
    for codes in scores["error_codes"].fillna(""):
        for code in str(codes).split(";"):
            if code:
                counts[code] = counts.get(code, 0) + 1
    return dict(sorted(counts.items(), key=lambda x: -x[1]))
