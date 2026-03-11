from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "tiago",
    "start_date": datetime(2024, 1, 1),
    "retries": 1
}

dag = DAG(
    "crypto_pipeline",
    default_args=default_args,
    description="Pipeline de coleta de criptomoedas",
    schedule_interval="@daily",
    catchup=False
)

run_extractor = BashOperator(
    task_id="extract_crypto_data",
    bash_command="python /opt/airflow/extractor/extract_crypto.py",
    dag=dag
)
