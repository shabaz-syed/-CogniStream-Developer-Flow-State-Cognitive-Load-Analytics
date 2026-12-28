"""Daily CogniStream synthetic data extraction and processing DAG."""
import os
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT_ROOT = os.getenv("COGNISTREAM_PROJECT_ROOT", "/opt/airflow/project")
PYTHON = os.getenv("COGNISTREAM_PYTHON", "python")

default_args = {
    "owner": "cognistream",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="cognistream_daily_pipeline",
    description="Extract synthetic GitHub, Slack and IDE events and process analytics",
    default_args=default_args,
    start_date=datetime(2026, 12, 1),
    schedule="0 6 * * *",
    catchup=False,
    tags=["cognistream", "analytics"],
) as dag:
    github = BashOperator(
        task_id="extract_github_events",
        bash_command=f"cd {PROJECT_ROOT} && {PYTHON} -m src.extractors.github_extractor",
    )
    slack = BashOperator(
        task_id="extract_slack_events",
        bash_command=f"cd {PROJECT_ROOT} && {PYTHON} -m src.extractors.slack_extractor",
    )
    ide = BashOperator(
        task_id="extract_ide_events",
        bash_command=f"cd {PROJECT_ROOT} && {PYTHON} -m src.extractors.ide_extractor",
    )
    process = BashOperator(
        task_id="process_developer_analytics",
        bash_command=f"cd {PROJECT_ROOT} && {PYTHON} -m src.pipeline.process_events",
    )

    [github, slack, ide] >> process
