from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'TanayaKarmakar',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='second_dag',
    default_args=default_args,
    description='This is our second airflow dag',
    start_date=datetime(2025, 12, 3, 11)
) as dag:
    task1 = BashOperator(
        task_id='task1_second_dag',
        bash_command='echo task1_second_dag'
    )

    task2 = BashOperator(
        task_id = "task2_second_dag",
        bash_command = "echo task2_second_dag"
    )

    task1.set_downstream(task2)