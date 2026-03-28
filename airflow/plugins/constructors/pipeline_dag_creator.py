from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

def build_pipeline_dag(config: dict) -> DAG:
    dag_id = f"{config['domain']}_{config['pipeline_name']}"
    schedule = config.get("schedule", "@daily")

    with DAG(
        dag_id=dag_id,
        start_date=datetime(2025, 1, 1),
        schedule=schedule,
        catchup=False,
        tags=[config["domain"], "lakehouse"],
    ) as dag:
        landing = BashOperator(
            task_id="landing",
            bash_command=f"echo landing {config['pipeline_name']}"
        )
        bronze = BashOperator(
            task_id="bronze",
            bash_command=f"echo bronze {config['pipeline_name']}"
        )
        prata = BashOperator(
            task_id="prata",
            bash_command=f"echo prata {config['pipeline_name']}"
        )
        ouro = BashOperator(
            task_id="ouro",
            bash_command=f"echo ouro {config['pipeline_name']}"
        )

        landing >> bronze >> prata >> ouro

    return dag
