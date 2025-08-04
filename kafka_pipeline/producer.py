import requests
import yaml
import os
from kafka import KafkaProducer
import json
from dotenv import load_dotenv

# Load .env and config
load_dotenv()
with open("config/config.yaml", "r") as f:
    config = yaml.safe_load(f)

# Kafka configuration
topic = config["kafka"]["topic"]
bootstrap_servers = config["kafka"]["bootstrap_servers"]
api_key = os.getenv("CONFLUENT_API_KEY")
api_secret = os.getenv("CONFLUENT_API_SECRET")

# Set up Kafka Producer
producer = KafkaProducer(
    bootstrap_servers=bootstrap_servers,
    security_protocol="SASL_SSL",
    sasl_mechanism="PLAIN",
    sasl_plain_username=api_key,
    sasl_plain_password=api_secret,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Fetch transport data
def fetch_transport_data():
    base_url = config["transportapi"]["base_url"]
    station = config["transportapi"]["station_code"]
    url = f"{base_url}{station}/live.json"
    params = {
        "app_id": os.getenv("TRANSPORT_API_ID"),
        "app_key": os.getenv("TRANSPORT_API_KEY"),
        "darwin": "false",
        "train_status": "passenger"
    }

    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        departures = data.get("departures", {}).get("all", [])
        return departures
    else:
        print("Failed to fetch data:", response.text)
        return []

# Send data to Kafka
def produce_to_kafka():
    records = fetch_transport_data()
    for record in records:
        producer.send(topic, record)
        print("Produced:", record["destination_name"])

    producer.flush()

if __name__ == "__main__":
    produce_to_kafka()
