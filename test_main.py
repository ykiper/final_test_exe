import json
from pathlib import Path
from unittest.mock import MagicMock, patch

# Replace 'main' with the actual name of your Python file if it's different
from main import (
    build_metadata_json,
    extract_metadata,
    send_to_kafka,
    kafka_config,
    process_files,
)


def test_extract_and_build_metadata(tmp_path):
    # 1. Setup: Create a temporary file
    test_file = tmp_path / "test_doc.txt"
    test_file.write_text("Hello Kafka!")

    # 2. Test extract_metadata
    raw_metadata = extract_metadata(test_file)

    assert 'metadata' in raw_metadata
    assert raw_metadata['metadata']['name'] == "test_doc.txt"
    assert raw_metadata['metadata']['size'] == 12  # "Hello Kafka!" is 12 bytes
    assert 'creation_time' in raw_metadata['metadata']

    # 3. Test build_metadata_json
    full_metadata = build_metadata_json(test_file)

    assert full_metadata['metadata']['file_path'] == str(test_file)
    assert full_metadata['metadata']['name'] == "test_doc.txt"


@patch('main.Producer')
def test_kafka_config(mock_producer_class):
    # Test that the producer is initialized with the correct config
    kafka_config()
    mock_producer_class.assert_called_once_with({'bootstrap.servers': 'kafka:9092'})


def test_send_to_kafka():
    # Setup: Create a mock producer and dummy metadata
    mock_producer = MagicMock()
    dummy_metadata = {'metadata': {'name': 'test.txt', 'size': 100}}

    # Action
    send_to_kafka(dummy_metadata, mock_producer)

    # Assertions
    expected_payload = json.dumps(dummy_metadata).encode("utf-8")

    # Verify produce was called with correct topic and bytes payload
    mock_producer.produce.assert_called_once_with(
        topic='file_metadata',
        value=expected_payload
    )
    # Verify poll was called to clear the buffer
    mock_producer.poll.assert_called_once_with(0)


@patch('main.kafka_config')
def test_process_files(mock_kafka_config, tmp_path):
    # Setup: Create a mock producer
    mock_producer = MagicMock()
    mock_kafka_config.return_value = mock_producer

    # Create 2 temporary files and 1 directory to test filtering
    file1 = tmp_path / "file1.txt"
    file1.write_text("data 1")

    file2 = tmp_path / "file2.txt"
    file2.write_text("data 2")

    sub_dir = tmp_path / "subfolder"
    sub_dir.mkdir()

    # Action
    process_files(str(tmp_path))

    # Assertions
    # produce() should be called exactly twice (the subfolder is ignored)
    assert mock_producer.produce.call_count == 2

    # poll() should be called exactly twice
    assert mock_producer.poll.call_count == 2

    # flush() must be called exactly once at the very end
    mock_producer.flush.assert_called_once()