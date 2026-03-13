from elasticsearch import Elasticsearch, helpers

class ElasticClient:

    def __init__(self, elastic_url):
        self.client = Elasticsearch(elastic_url)

    def save(self, index_name, metadata, index_id):
        resp = self.client.index(index="elastic", id=index_id, document=metadata)
        print(resp)



