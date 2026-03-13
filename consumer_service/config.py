import os
from confluent_kafka import Consumer
from dotenv import load_dotenv

load_dotenv()

class Config:

    def __init__(self):
        self.bootstrap_servers = os.getenv("BOOTSTRAP_SERVERS")
        self.group_id = os.getenv("KAFKA_GROUP_ID")
        self.mongodb_uri = os.getenv("MONGODB_URI")
        self.db_name = os.getenv("DB_NAME")
        self.elastic_url = os.getenv("ELASTIC_URL")
        self.topic = os.getenv("KAFKA_TOPIC")


    def validate(self):

        missing = [k for k,v in {"bootstrap.servers": self.bootstrap_servers,
                    "group.id": self.group_id}.items() if not v]

        if missing:
            raise EnvironmentError(f"missing environments: {missing}")

