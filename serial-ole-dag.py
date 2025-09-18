from __future__ import annotations

import pendulum

from airflow.models.dag import DAG
from airflow.operators.bash import BashOperator

# Default arguments applied to all tasks in the DAG.

with DAG(
    dag_id="serial_ole_tasks_dag",
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    schedule=None,
    catchup=False,
    tags=["ole", "serial"],
) as dag:
    # Task 1: First step: Print the START message
    start_task = BashOperator(
        task_id="start_task",
        bash_command="echo 'Starting the serial process...'",
    )

    # Task 2: Second serial step that will run after start_task.
    process_data_task = BashOperator(
        task_id="process_data_task",
        bash_command="echo 'Processing step'",
    )

    # Task 3: Third serial step that will run after process_data_task.
    analyze_results_task = BashOperator(
        task_id="analyze_results_task",
        bash_command="echo 'Analyzing step...'",
    )

    # Task 4: Final step that will run after analyze_results_task.
    end_task = BashOperator(
        task_id="end_task",
        bash_command="echo 'Successfull completion !'",
    )

    # Setting up the dependencies
    
    start_task >> process_data_task >> analyze_results_task >> end_task
