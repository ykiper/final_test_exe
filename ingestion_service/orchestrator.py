from metadata_extractor import MetadataExtractor
from kafka_producer import KafkaProducer
import logging
from pathlib import Path

class FileProcessor:

    def __init__(self, metadata: MetadataExtractor, kafka: KafkaProducer):
        self.metadata = metadata
        self.kafka = kafka
        # self.logger = logger

    def process_files(self, dir_path):
        p = Path(dir_path)
        for file_path in p.iterdir():
            metadata = self.metadata.extract_metadata(file_path)
            self.kafka.publish(metadata)
            self.kafka.producer.flush()
