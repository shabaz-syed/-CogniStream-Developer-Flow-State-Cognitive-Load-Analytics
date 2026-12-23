
import json
from pathlib import Path

import pandas as pd
import streamlit as st

# Project paths
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"
IMAGE_DIR = ROOT / "visualizations"

KPI_FILE = DATA_DIR / "dashboard_kpis.json"

st.set_page_config(
    page_title="CogniStream Analytics",
    page_icon="🧠",
    layout="wide"
)

# Load actual project data
with open(KPI_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

kpis = data["overall_kpis"]
developers = pd.DataFrame(data["developer_metrics"])

# Dashboard styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🧠 CogniStream")
st.subheader("Developer Flow-State & Cognitive Load Analytics")
st.caption("Developer activity monitoring and workflow analytics")

st.info(
    "Synthetic demonstration data. Event-free time is not "
    "a direct measurement of cognitive flow."
)

st.divider()

# Overall KPIs
st.header("Overall Performance")

col1, col2, col3 = st.columns(3)

col1.metric("Total Developers", kpis["total_developers"])
col2.metric("Total Coding Time", f'{kpis["total_coding_minutes"]} min')
col3.metric("Slack Events", kpis["total_slack_events"])

col4, col5, col6 = st.columns(3)

col4.metric("Automated Alerts", kpis["total_automated_alerts"])
col5.metric(
    "Average Longest Event-Free Interval",
    f'{kpis["average_longest_event_free_minutes"]} min'
)
col6.metric(
    "Average Long-Interval Percentage",
    f'{kpis["average_long_interval_percentage"]}%'
)

st.divider()

# Developer comparison
st.header("Developer Activity Comparison")

st.dataframe(
    developers,
    use_container_width=True,
    hide_index=True
)

left, right = st.columns(2)

with left:
    st.subheader("Coding Duration")
    coding_data = developers.set_index("developer_id")[
        ["session_duration_minutes"]
    ]
    st.bar_chart(coding_data)

with right:
    st.subheader("Slack Activity")
    slack_data = developers.set_index("developer_id")[
        ["total_slack_events", "automated_alerts"]
    ]
    st.bar_chart(slack_data)

st.divider()

# Event-free interval analysis
st.header("Flow Interval Analysis")

left, right = st.columns(2)

with left:
    st.subheader("Longest Event-Free Interval")
    interval_data = developers.set_index("developer_id")[
        ["longest_event_free_minutes"]
    ]
    st.bar_chart(interval_data)

with right:
    st.subheader("Long-Interval Percentage")
    percentage_data = developers.set_index("developer_id")[
        ["long_interval_percentage"]
    ]
    st.bar_chart(percentage_data)

st.divider()

# Existing visualizations
st.header("Project Visualizations")

image_files = [
    ("Coding Duration Comparison", "coding_duration_comparison.png"),
    ("Long Event-Free Percentage", "long_event_free_percentage.png"),
    ("Longest Event-Free Interval", "longest_event_free_interval.png"),
    ("Slack Activity Comparison", "slack_activity_comparison.png")
]

for title, filename in image_files:
    image_path = IMAGE_DIR / filename
    if image_path.exists():
        st.subheader(title)
        st.image(str(image_path), use_container_width=True)

st.divider()

# Developer details
st.header("Individual Developer Analytics")

selected_developer = st.selectbox(
    "Select Developer",
    developers["developer_id"].tolist()
)

developer = developers[
    developers["developer_id"] == selected_developer
].iloc[0]

a, b, c = st.columns(3)

a.metric("Coding Minutes", int(developer["session_duration_minutes"]))
b.metric("Slack Events", int(developer["total_slack_events"]))
c.metric(
    "Longest Event-Free Interval",
    f'{int(developer["longest_event_free_minutes"])} min'
)

st.json(developer.to_dict())

st.divider()

st.caption(
    "CogniStream | Developer Flow-State & Cognitive Load Analytics | "
    "Synthetic demonstration dataset"
)
