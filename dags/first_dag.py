from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'TanayaKarmakar',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='first_dag_version3',
    default_args=default_args,
    description='This is our airflow dag',
    start_date=datetime(2025, 12, 3, 11)
) as dag:
    task1 = BashOperator(
        task_id='print_date',
        bash_command='echo hello world, this is first task'
    )

    task2 = BashOperator(
        task_id = "task2",
        bash_command = "echo this is second task, this will run after task2"
    )

    task3 = BashOperator(
        task_id = "task3",
        bash_command = "echo this is third task, this will run after task1 but at the same time as task2"
    )

    task1.set_downstream([task2, task3])