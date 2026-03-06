from pathlib import Path
from confluent_kafka import Producer
import json


def kafka_config():
    producer = Producer({'bootstrap.servers': 'kafka:9092'})
    return producer


def process_files(dir_path):
    producer = kafka_config()
    p = Path(dir_path)
    for file_path in p.iterdir():
        metadata = extract_metadata(file_path)
        send_to_kafka(metadata, producer)
    producer.flush()

def extract_metadata(file_path: Path):
    size = file_path.stat().st_size
    name = file_path.name
    creation_time = file_path.stat().st_birthtime
    metadata =  {'metadata': {'name':name, 'size': size, 'creation_time': creation_time}}
    metadata['metadata']['file_path'] = str(file_path)
    return metadata


def send_to_kafka(metadata, producer):
    producer.produce(topic='file_metadata',
                     value=json.dumps(metadata).encode("utf-8"))


print(extract_metadata(Path(r"c:\podcasts")))

