from airflow import DAG
from datetime import timedelta, datetime
from airflow.providers.standard.operators.python import PythonOperator


default_args = {
    'owner': 'Tanayak',
    'retries': 5,
    'retry_delay': timedelta(minutes=5),
}

def get_name():
    return "Tanaya"

def greet_with_name_age(age, ti):
    name = ti.xcom_pull(task_ids='get_name_task')
    print("Hello, my name is {} and I am {} years old.".format(name, age))

with DAG(
    default_args=default_args,
    dag_id='data_sharing_via_xCom_v2',
    description='Our first dag using Python Operators',
    start_date=datetime(2025, 12, 3),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id = 'greet_task',
        python_callable = greet_with_name_age,
        op_kwargs = {'age': 36}
    )

    task2 = PythonOperator(
        task_id='get_name_task',
        python_callable=get_name
    )

    task2 >> task1
