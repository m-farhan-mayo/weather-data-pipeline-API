from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'farhan',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='weather_dbt_pipeline',
    default_args=default_args,
    description='Weather pipeline with dbt transformations',
    schedule_interval=timedelta(hours=1),
    start_date=datetime(2025, 11, 1),
    catchup=False,
    tags=['dbt', 'weather'],
) as dag:

    extract_load = BashOperator(
        task_id='extract_load',
        bash_command='echo "Pretend we are loading data into Postgres..."',
    )

    run_dbt = BashOperator(
        task_id='run_dbt',
        bash_command='docker exec dbt_container dbt run --project-dir /usr/app',
    )

    extract_load >> run_dbt
