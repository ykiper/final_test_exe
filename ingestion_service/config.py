import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    def __init__(self):
        self.dir_path = os.getenv("DIR_PATH")
        self.bootstrap_servers = os.getenv("BOOTSTRAP_SERVERS")
        self.topic = os.getenv("KAFKA_TOPIC")

    def validate(self):
        missing = []

        if not self.dir_path:
            missing.append("dir_path")
        if not self.bootstrap_servers:
            missing.append("bootstrap_servers")

        if missing:
            raise EnvironmentError(f"missing environment: {missing}")

