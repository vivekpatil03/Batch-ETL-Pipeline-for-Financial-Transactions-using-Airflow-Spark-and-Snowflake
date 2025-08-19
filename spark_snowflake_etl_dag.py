from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'your_name',
    'depends_on_past': False,
    'start_date': datetime(2025, 8, 20),
    'email_on_failure': True,
    'email_on_retry': False,
    'email': ['your.email@example.com'],  # set your email for alerts
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'spark_snowflake_daily_etl',
    default_args=default_args,
    schedule_interval='0 1 * * *',  # daily at 1 AM
    catchup=False,
    max_active_runs=1,
)

spark_submit_cmd = (
    "spark-submit "
    "--packages org.apache.hadoop:hadoop-aws:3.3.1,com.amazonaws:aws-java-sdk-bundle:1.11.1026 "
    "--jars D:/DBDA_Projects/JARs/spark-snowflake_2.12-2.16.0-spark_3.4.jar,D:/DBDA_Projects/JARs/snowflake-jdbc-3.13.32.jar "
    "--py-files D:/DBDA_Projects/include.zip "
    "D:/DBDA_Projects/BigdataProject/.venv/Include/main.py"
)

run_spark = BashOperator(
    task_id='run_spark_etl',
    bash_command=spark_submit_cmd,
    dag=dag,
)

run_spark
