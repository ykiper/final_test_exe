from orchestrator import ConsumerHandler
from config import Config
from consumer import KafkaConsumer
from elastic_client import ElasticClient
from mongo_client import GridFSStorage
from mongo_client import MongoClient
import os
import sys


def main():
    config = Config()
    try:
        config.validate()

    except EnvironmentError as e:
        sys.exit(1)

    consumer = KafkaConsumer(config.bootstrap_servers,config.topic, config.group_id)
    elastic_client = ElasticClient(config.elastic_url)
    mongo_client = GridFSStorage(config.mongodb_uri, config.db_name)

    consumer_handler = ConsumerHandler(consumer, elastic_client, mongo_client)
    consumer_handler.run()






if __name__ == "__main__":
    main()