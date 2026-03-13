from confluent_kafka import  Producer
from config import Config
from metadata_extractor import MetadataExtractor
from kafka_producer import KafkaProducer
from orchestrator import FileProcessor
import os
import sys


def main():
    config = Config()
    try:
        config.validate()

    except EnvironmentError as e:
        sys.exit(1)

    metadata = MetadataExtractor()
    producer = KafkaProducer(config.bootstrap_servers, config.topic)

    file_processor = FileProcessor(metadata, producer)
    file_processor.process_files(r'C:\\podcasts')






if __name__ == "__main__":
    main()
