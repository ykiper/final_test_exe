import logging
from pathlib import Path

class MetadataExtractor:

    # def __init__(self, logger:logging.Logger):
    #     self.logger = logger


    def extract_metadata(self, file_path: Path):
        size = file_path.stat().st_size
        name = file_path.name
        creation_time = file_path.stat().st_birthtime
        file_json = {'metadata': {'name': name, 'size': size, 'creation_time': creation_time},
                    'file_path': str(file_path)}
        return file_json
