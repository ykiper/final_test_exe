import pymongo.errors
from pymongo import MongoClient
from gridfs import GridFSBucket
from pathlib import Path

class GridFSStorage:

    def __init__(self, mongodb_uri, db_name):
        self.mongo_uri = mongodb_uri
        self.client = MongoClient(mongodb_uri)
        self.db = self.client[db_name]
        self.fs_bucket = GridFSBucket(self.db)


    def save(self, file_path: Path, file_id):
        try:
            with open(file_path, 'rb') as file_data:
                self.fs_bucket.upload_from_stream_with_id(file_id, Path(file_path).name, file_data)

        except pymongo.errors.ConnectionFailure as e:
            print(f"Could not connect to mongodb: {e}")
        except FileNotFoundError:
            print(f"Error: the file {file_path} was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")


