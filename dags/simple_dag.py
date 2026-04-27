from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# function to run
def print_hello():
    print("Hello Manisha 👋")
    print("Airflow is working correctly 🚀")

# define DAG
with DAG(
    dag_id="simple_print_dag",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    task1 = PythonOperator(
        task_id="print_task",
        python_callable=print_hello
    )