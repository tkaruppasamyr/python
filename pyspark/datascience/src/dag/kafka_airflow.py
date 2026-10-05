from utile.event.lifcycle import shutdown_handler
from utile.kafka.kafka_service import KafkaService
from airflow.models import DagModel
from airflow import settings
from sqlalchemy.exc import OperationalError
from sqlalchemy import text
from airflow import DAG
from datetime import datetime
from airflow.providers.standard.operators.python import PythonOperator

def trigger_airflow(message: dict):
    print("triggering process")
    with DAG(
        dag_id="hello",
        start_date=datetime.now(),
        schedule=None,
        catchup=False,
        max_active_runs=1
    ) as tag:

        print("heeloo : ",message)
        process = PythonOperator(
            task_id="process",
            python_callable=lambda:print(f"Triggering Airflow DAG with message: {message}")
        )
    


def kafka_listener():
    print("Starting Kafka listener...")
    """
    This function is responsible for maintaining the DAGs in Airflow.
    It checks the status of the DAGs and performs necessary actions to ensure they are running smoothly.
    """
    kafka = KafkaService(group_id="dag_maintanance_group")
    while not shutdown_handler.is_shutting_down():
        # print("Checking DAG status...")
        
        kafka_consumer = kafka.consumer_message(topic="file_upload_status", poll_timeout=1.0)

        if kafka_consumer is None:
            continue  # No message received, continue to the next iteration

        print(f"Received message from Kafka: {kafka_consumer}")
        trigger_airflow(kafka_consumer)



def airflow_dag_listener():
    session = None
    try:
        print("Starting Airflow DAG listener...")
        session = settings.Session()
        session.execute(text("SELECT 1"))
        print("✅ Connected to Airflow metadata DB")

        dags = session.query(DagModel).all()
        for dag in dags:
            print(f"DAG ID: {dag.dag_id}, Is Paused: {dag.is_paused}, interval: {dag.schedule_interval}")

    except OperationalError as e:
        print(f"Error connecting to Airflow metadata DB: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        if session:
            session.close()