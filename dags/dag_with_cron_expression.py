from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'airflow',
    'retries': 3,
    'retry_delay': timedelta(minutes=2),
}


with DAG(
    dag_id='dag_with_cron_expression_v03',
    default_args=default_args,
    start_date=datetime(2025, 11, 30),
    schedule='0 0 * * *',
    catchup=True
) as dag:
    task1 = BashOperator(
        task_id = 'print_task1',
        bash_command = 'echo "This is a simple bash command"',
    )

