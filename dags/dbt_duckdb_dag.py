import os
import shlex
from pathlib import Path
from datetime import datetime, timezone

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

DBT_DIR = Path(os.environ.get(
    "DBT_PROJECT_DIR",
    str(Path(__file__).resolve().parents[1] / "dbt_duckdb_project"),
)).resolve()
PROJECT = shlex.quote(str(DBT_DIR))

with DAG(
    dag_id="dbt_duckdb_pipeline",
    start_date=datetime(2024, 1, 1, tzinfo=timezone.utc),
    default_args={"owner": "melissa", "retries": 1},
    description="Build and validate dimensional models in DuckDB",
    schedule=None,
    catchup=False,
    max_active_runs=1,
    tags=["dbt", "duckdb", "portfolio"],
) as dag:
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=f"cd {PROJECT} && dbt build --profiles-dir {PROJECT}",
    )
