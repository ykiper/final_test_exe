
from confluent_kafka import Consumer
import json
from config import Config

consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "file_processor",
    "auto.offset.reset": "earliest"
}




class KafkaConsumer:

    def __init__(self, bootstrap_servers, topic_name, group_id):
        self.topic_name = topic_name
        self.consumer = Consumer({"bootstrap.servers": bootstrap_servers,
                        "group.id": group_id,
                        "auto.offset.reset": "earliest",
                        "enable.auto.commit": True})


    def start(self, callback):
        consumer = Consumer(consumer_config)
        consumer.subscribe([self.topic_name])
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print("Consumer error: {}".format(msg.error()))
                continue

            event = json.loads(msg.value().decode('utf-8'))
            callback(event)

            print('Received message: {}'.format(msg.value().decode('utf-8')))


