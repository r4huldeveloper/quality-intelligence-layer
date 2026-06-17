"""Quality Intelligence Layer — command-center dashboard."""

from __future__ import annotations

import streamlit as st

from components.overview import render_overview
from components.report import render_report
from components.reviewers import render_reviewers
from components.rework import render_rework
from components.tasks import render_tasks
from components.theme import inject_theme
from components.ui.nav_shell import render_nav_brand, render_nav_context, render_nav_hint
from data_loader import (
    batch_file_exists,
    batch_file_mtime,
    batch_file_mtime_ts,
    clear_dashboard_cache,
    load_all,
)


def _get_data() -> dict:
    current_mtime = batch_file_mtime_ts()
    cached_mtime = st.session_state.get("data_mtime")
    if current_mtime is not None and cached_mtime != current_mtime:
        clear_dashboard_cache()
        st.session_state.data_mtime = current_mtime

    if "dashboard_data" not in st.session_state:
        st.session_state.dashboard_data = load_all()
        st.session_state.data_mtime = current_mtime
    return st.session_state.dashboard_data


def page_overview():
    render_overview(_get_data())


def page_rework():
    render_rework(_get_data())


def page_tasks():
    render_tasks(_get_data())


def page_reviewers():
    render_reviewers(_get_data())


def page_report():
    render_report(_get_data())


st.set_page_config(
    page_title="Quality Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_theme()

if not batch_file_exists():
    st.markdown("## Quality Intelligence")
    st.warning("No batch data found.")
    st.markdown(
        """
        **Quick setup**
        1. `python scripts/create_sample_db.py`
        2. `python run_quality_check.py`
        3. Refresh this page
        """
    )
    st.stop()

with st.sidebar:
    render_nav_brand()
    data = _get_data()
    render_nav_context(data["batch"]["batch_id"], batch_file_mtime())
    if st.button("Refresh data", use_container_width=True, type="primary"):
        clear_dashboard_cache()
        st.rerun()
    render_nav_hint()

pages = [
    st.Page(page_overview, title="Overview", icon=":material/dashboard:", default=True),
    st.Page(page_rework, title="Rework Queue", icon=":material/build:"),
    st.Page(page_tasks, title="Task Explorer", icon=":material/task:"),
    st.Page(page_reviewers, title="Reviewers", icon=":material/group:"),
    st.Page(page_report, title="Client Report", icon=":material/description:"),
]

pg = st.navigation(pages, position="top")
pg.run()
