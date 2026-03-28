from pathlib import Path
import json
from airflow.plugins.constructors.pipeline_dag_creator import build_pipeline_dag

PIPELINES_ROOT = Path("/opt/airflow/configs/pipelines")

for json_file in PIPELINES_ROOT.rglob("*.json"):
    with json_file.open("r", encoding="utf-8") as f:
        config = json.load(f)
    if config.get("active", True):
        dag = build_pipeline_dag(config)
        globals()[dag.dag_id] = dag
