from pathlib import Path
import hashlib
from consumer import KafkaConsumer
from mongo_client import GridFSStorage
from elastic_client import ElasticClient


class ConsumerHandler:

    def __init__(self,consumer: KafkaConsumer,
                 elastic_client: ElasticClient,
                 mongo_client: GridFSStorage):
        self.consumer = consumer
        self.elastic_client = elastic_client
        self.mongo_client = mongo_client


    def handle_event(self, event):
        metadata = event['metadata']
        file_path = event['file_path']
        file_id = self.generate_unique_id(metadata)
        self.mongo_client.save(file_path, file_id)
        self.elastic_client.save(Path(file_path).name, metadata, file_id)

    def run(self):
        self.consumer.start(callback=self.handle_event)


    def generate_unique_id(self, metadata):
        name = metadata['name']
        size = metadata['size']
        id_str = f"{name}_{size}"
        hash_object = hashlib.sha256(id_str.encode("utf-8"))
        hex_dig = hash_object.hexdigest()
        return hex_dig

