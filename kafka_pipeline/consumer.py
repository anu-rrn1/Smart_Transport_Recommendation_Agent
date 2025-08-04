import os
import json
import yaml
from kafka import KafkaConsumer
from dotenv import load_dotenv
from agent.vector import store_texts_in_vector_db # Import your Pinecone storage function
import logging

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

with open("config/config.yaml", "r") as f:
    config = yaml.safe_load(f)

topic = config["kafka"]["topic"]
bootstrap_servers = config["kafka"]["bootstrap_servers"]
api_key = os.getenv("CONFLUENT_API_KEY")
api_secret = os.getenv("CONFLUENT_API_SECRET")

def process_transport_record(record):
    """
    Processes a single transport record and formats it for vector storage.
    You'll need to refine this based on the exact structure of your Transport API data.
    """
    try:
        # Example processing - adapt this to your actual data structure
        destination = record.get("destination_name", "N/A")
        operator = record.get("operator_name", "N/A")
        status = record.get("status", "On time")
        expected_departure = record.get("expected_departure_time", "N/A")
        platform = record.get("platform", "N/A")
        mode = record.get("mode", "train") # Assuming it's train data from this API

        text_to_embed = (
            f"A {mode} to {destination}, operated by {operator}, "
            f"is expected to depart at {expected_departure} from Platform {platform}. "
            f"Current status: {status}."
        )
        metadata = {
            "destination": destination,
            "operator": operator,
            "status": status,
            "expected_departure_time": expected_departure,
            "platform": platform,
            "mode": mode,
            # Add any other useful metadata here for filtering/retrieval
            "unique_id": record.get("service_uid", f"{destination}-{expected_departure}") # Essential for updates/deletes later
        }
        return text_to_embed, metadata
    except Exception as e:
        logging.error(f"Error processing record: {record} - {e}")
        return None, None

def consume_from_kafka_and_store():
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers=bootstrap_servers,
        security_protocol="SASL_SSL",
        sasl_mechanism="PLAIN",
        sasl_plain_username=api_key,
        sasl_plain_password=api_secret,
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
        auto_offset_reset="earliest", # Start consuming from the beginning if no offset is committed
        group_id="pinecone_ingestor_group" # Use a consumer group ID
    )
    logging.info(f"Kafka consumer started for topic: {topic}")

    for message in consumer:
        logging.info(f"Received message: {message.value.get('destination_name', 'Unknown Destination')}")
        text, metadata = process_transport_record(message.value)
        if text and metadata:
            try:
                # Pinecone's add_texts expects a list of texts and a list of metadatas
                store_texts_in_vector_db([text], [metadata])
                logging.info(f"Stored text for {metadata.get('destination')} in Pinecone.")
            except Exception as e:
                logging.error(f"Error storing in Pinecone: {e}")

if __name__ == "__main__":
    consume_from_kafka_and_store()