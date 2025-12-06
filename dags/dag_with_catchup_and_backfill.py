from airflow import DAG
from airflow.example_dags.example_trigger_target_dag import bash_task
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'retries': 3,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id = 'dag_with_catchup_and_backfill_v01',
    default_args=default_args,
    start_date = datetime(2025, 11, 30),
    schedule='@daily',
    catchup=True
) as dag:
    task1 = BashOperator(
        task_id = 'task1',
        bash_command = 'echo "This is a simple bash command"',
    )