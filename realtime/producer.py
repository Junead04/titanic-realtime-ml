from kafka import KafkaProducer
import pandas as pd
import json
import time

# Kafka producer
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Load passenger data
df = pd.read_csv("../data/featured_test.csv")

topic_name = "titanic_passengers"

print("🚀 Sending passenger data to Kafka...")

for _, row in df.iterrows():
    message = row.to_dict()
    producer.send(topic_name, value=message)
    print("Sent:", message)
    time.sleep(1)  # simulate real-time streaming

producer.flush()
producer.close()
