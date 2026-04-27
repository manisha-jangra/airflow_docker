from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

DBT_PROJECT_DIR = "/opt/dbt_projects/ecommercev2_dbt/ecommerce_project"
ENV_PATH = "/opt/dbt_projects/ecommercev2_dbt/.env"

default_args = {
    "owner": "manisha",
}

with DAG(
    dag_id="dbt_ecommerce_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
) as dag:

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command=f"""
        set -e
        cd {DBT_PROJECT_DIR}

        # Load environment variables safely
        set -a
        source {ENV_PATH}
        set +a

        echo "DBT HOST: $DBT_HOST"

        dbt run
        """,
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command=f"""
        set -e
        cd {DBT_PROJECT_DIR}

        set -a
        source {ENV_PATH}
        set +a

        dbt test
        """,
    )

    dbt_run >> dbt_test