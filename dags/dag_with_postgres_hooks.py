import csv
import logging
from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.amazon.aws.hooks.s3 import S3Hook

default_args = {
    'owner': 'Tanayak',
    'retries': 3,
    'retry_delay': timedelta(minutes=5)
}

def postgres_to_s3(ds_nodash):
    #step 1: query data from postgres table db and save into text file
    hook = PostgresHook(postgres_conn_id='postgres_localhost')
    conn = hook.get_conn()
    cursor = conn.cursor()
    cursor.execute("select * from orders where date <= '2022-05-01'")

    file_name = f"dags/get_orders_{ds_nodash}.txt"
    with open(file_name, "w") as f:
        writer = csv.writer(f)
        writer.writerow([i[0] for i in cursor.description])
        writer.writerows(cursor)
        logging.info(f"Saved orders in text %s", file_name)

    cursor.close()
    conn.close()

    #step 2: upload text file to s3/minio bucket
    s3_hook = S3Hook(aws_conn_id='minio_localhost')
    s3_hook.load_file(
        filename=file_name,
        key=f"orders/{ds_nodash}.txt",
        bucket_name='airflow',
        replace=True
    )

with DAG(
    dag_id='dag_with_postgres_hooks_v02',
    default_args=default_args,
    start_date=datetime(2025, 12, 1),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id = 'postgres_to_s3',
        python_callable=postgres_to_s3
    )