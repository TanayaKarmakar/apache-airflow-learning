from datetime import timedelta

from airflow import DAG
from datetime import timedelta, datetime
from airflow.providers.standard.operators.python import PythonOperator

default_args = {
    'owner': 'Tanayak',
    'retries': 5,
    'retry_delay': timedelta(minutes=5),
}

def greet():
    print("Hello, Airflow!")

def greet2(name, age):
    print("Hello, my name is {} and I am {} years old.".format(name, age))

with DAG(
    default_args=default_args,
    dag_id='our_dag_with_python_ops_v2',
    description='Our first dag using Python Operators',
    start_date=datetime(2025, 12, 3),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id = 'greet_task',
        python_callable = greet2,
        op_kwargs = {'name': 'Tanaya', 'age': 36}
    )
