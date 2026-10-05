from confluent_kafka import Producer, Consumer, KafkaError, KafkaException
from confluent_kafka.admin import AdminClient
import asyncio
from confluent_kafka.aio import AIOConsumer
import logging
import sys
from contextlib import contextmanager


logger = logging.getLogger(__name__)

_rdkafka_log = logging.getLogger("kafka")
_rdkafka_log.addHandler(logging.NullHandler())
_rdkafka_log.propagate = False

BOOTSTRAP_KAFKA = "localhost:29092,localhost:39092,localhost:49092"

def check_kafka_connections():
    conf = {
        "bootstrap.servers": BOOTSTRAP_KAFKA,
        "socket.timeout.ms" : 3000,
        "socket.connection.setup.timeout.ms":3000
        }
    try:
        admin = AdminClient(conf,logger=_rdkafka_log).list_topics(timeout=10)
    except KafkaException as e:
        logger.error(f"KafkaException: {e}")
        raise KafkaException(f"Kafka unreachable at {BOOTSTRAP_KAFKA}: {e}")
    return f"{len(admin.brokers)} broker(s), {len(admin.topics)} topic(s)"




class KafkaService:
    def __init__(self, group_id: str = None):
        self.__producer = Producer({'bootstrap.servers': BOOTSTRAP_KAFKA,
                                    "enable.idempotence": "true", #no duplicates on retry
                                    "acks": "all", #wait for all replicas to ack
                                    "linger.ms": 5, #wait for 5ms before sending
                                    "compression.type": "lz4"
                                    })
        self.__consumer = Consumer({'bootstrap.servers': BOOTSTRAP_KAFKA,
                                    'group.id': group_id,
                                    'auto.offset.reset': 'earliest'
                                    })
        self.__kafka_conf = ({'bootstrap.servers': BOOTSTRAP_KAFKA})


    def delivery_report(err, msg):
        if err is not None:
            print(f"Delivery failed: {err}")
        else:
            print(
                f"Delivered to {msg.topic()} "
                f"[{msg.partition()}] offset {msg.offset()}"
            )
    

    def produce_message(self, topic: str, key: str, value: str):

        try:
            self.__producer.produce(topic, key=key, value=value, callback=self.delivery_report)
            self.__producer.flush()
        except KafkaException as e:
            print(f"Kafka Exception: {e}")

    def consumer_message(self, topic: str, poll_timeout: float = 1.0):
        self.__consumer.subscribe([topic])
        msg = self.__consumer.poll(poll_timeout)

        if msg is None:
            return None
        elif not msg.error():
            return msg.value().decode('utf-8')
        else:
            # print("Consumer error: {}".format(msg.error()))
            return None
        
    
    def p_close(self): # Close the producer privately
        self.__producer.close()

    def __del__(self):
        self.close()

    def close(self):
        if self.__consumer:
            self.__consumer.close() 
