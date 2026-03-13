from confluent_kafka import Producer
import json




class KafkaProducer:

    def __init__(self, bootstrap_servers, topic):
        self.topic = topic
        self.producer = Producer({"bootstrap.servers": bootstrap_servers})

    def delivery_report(self, err, msg):
        if err:
            print(f"❌ Delivery failed: {err}")
        else:
            print(f"✅ Delivered {msg.value().decode("utf-8")}")
            print(f"✅ Delivered to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")

    def publish(self, metadata):
        self.producer.produce(topic=self.topic,
                         value=json.dumps(metadata).encode("utf-8"),
                              callback=self.delivery_report)


