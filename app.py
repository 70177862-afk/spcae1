"""SpaceXL: Futuristic SpaceX Launch Intelligence Dashboard."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from api.spacex_client import get_spacex_data
from components.ui import (
    ai_briefing,
    hero_header,
    kpi_grid,
    render_sidebar,
    section_header,
    telemetry_strip,
)
from styles.theme import inject_global_styles
from utils.data_processing import build_dashboard_frames
from utils.metrics import compute_kpis, generate_ai_insights


st.set_page_config(
    page_title="SpaceXL | AI Launch Intelligence",
    page_icon="SX",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main() -> None:
    """Render the mission control landing page."""
    inject_global_styles()
    render_sidebar(active_page="Mission Control")

    data = get_spacex_data()
    frames = build_dashboard_frames(data)
    kpis = compute_kpis(frames)
    insights = generate_ai_insights(frames, kpis)

    hero_header(
        eyebrow="AI Aerospace Command System",
        title="SpaceX Launch Intelligence",
        subtitle=(
            "A cinematic mission control interface for launch cadence, "
            "rocket reliability, payload strategy, landing recovery, and AI risk signals."
        ),
    )

    telemetry_strip(frames)
    kpi_grid(kpis)

    left, right = st.columns([1.35, 1])
    with left:
        section_header("Global Mission Overview", "Fleet-scale launch performance and operational tempo")
        from charts.launch_charts import launches_over_time_chart, success_trend_chart

        st.plotly_chart(launches_over_time_chart(frames["launches"], freq="YE"), use_container_width=True)
        st.plotly_chart(success_trend_chart(frames["launches"]), use_container_width=True)

    with right:
        ai_briefing("AI Mission Director", insights[:5])

        section_header("Live Launch Status", "Simulated telemetry from the active operations loop")
        st.markdown(
            """
            <div class="status-grid">
                <div class="status-card"><span>COUNTDOWN</span><strong>T- 04:21:09</strong></div>
                <div class="status-card"><span>VEHICLE</span><strong>FALCON 9</strong></div>
                <div class="status-card"><span>RANGE</span><strong class="ok">GO</strong></div>
                <div class="status-card"><span>WEATHER</span><strong class="warn">82%</strong></div>
            </div>
            """,
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    main()
