from concurrent.futures import ThreadPoolExecutor
from src.dag.kafka_airflow import kafka_listener,airflow_dag_listener

def app_main():
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(kafka_listener)
        # executor.submit(airflow_dag_listener)

        # Keep main process alive while both listeners run executor.shutdown(wait=True)
        executor.shutdown(wait=True)
