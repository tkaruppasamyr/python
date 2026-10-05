import signal
import threading, sys
from confluent_kafka import KafkaException
from utile.kafka.kafka_service import check_kafka_connections
from utile.airflow.airflow_service import check_airflow_connections
from utile.logging.logging_config import setup_logging,get_logger
from utile.event.lifcycle import shutdown_handler
from src.app_main import app_main

import logging

setup_logging(level="INFO", console=True)

logger = get_logger("main")

CHECK = {
    "kafka": check_kafka_connections,
    "airflow": check_airflow_connections,
    "spark": None,
    "redis": None,
    "mongodb": None
    }

def shutdown(signum=None, frame=None):
    logger.info("Shutdown signal %s received. Stopping the applicationss...", signum)
    shutdown_handler.request_shutdown()



def service_connections():
    faild= []
    for name, fn in CHECK.items():

        if fn is None:
            continue
        try:
            logger.info("Checking %s connection...", name)
            logger.info(fn())
        except Exception as e:
            logger.error("Error %s : %s", name, e)
            faild.append(name)
    if faild:
        raise RuntimeError(f"Service connection check failed: {faild}")

def main():
    shutdown_handler.init_signal_handlers()

    try:
        service_connections()
        app_main()
    except KeyboardInterrupt:
        print("KeyboardInterrupt received. Shutting down gracefully...", file=sys.stderr)
        shutdown_handler.request_shutdown()
        sys.exit(0)

    except RuntimeError as e:
            print(f"RuntimeError: {e}", file=sys.stderr)
            sys.exit(1)

    except Exception as e:
        print(f"unreachable at: {e}", file=sys.stderr)
        sys.exit(1)
    
    

if __name__ == '__main__':
    main()
    sys.exit(0)