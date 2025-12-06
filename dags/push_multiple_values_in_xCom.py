from airflow import DAG
from datetime import timedelta, datetime
from airflow.providers.standard.operators.python import PythonOperator


default_args = {
    'owner': 'Tanayak',
    'retries': 5,
    'retry_delay': timedelta(minutes=5),
}


def get_name(ti):
    ti.xcom_push(key='first_name', value='Tanaya')
    ti.xcom_push(key='last_name', value='Karmakar')

def get_age(ti):
    ti.xcom_push(key = 'age', value = 36)

def greet_with_name_age(ti):
    first_name = ti.xcom_pull(task_ids='get_name_task', key='first_name')
    last_name = ti.xcom_pull(task_ids='get_name_task', key='last_name')
    name = f"{first_name} {last_name}"

    age = ti.xcom_pull(task_ids='get_age_task', key='age')
    print("Hello, my name is {} and I am {} years old.".format(name, age))

with DAG(
    default_args=default_args,
    dag_id='multi_data_sharing_via_xCom_v2',
    description='Our first dag using Python Operators',
    start_date=datetime(2025, 12, 3),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id = 'greet_task',
        python_callable = greet_with_name_age
    )

    task2 = PythonOperator(
        task_id='get_age_task',
        python_callable=get_age
    )

    task3 = PythonOperator(
        task_id='get_name_task',
        python_callable=get_name
    )

    [task2, task3] >> task1
