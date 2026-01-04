from kafka import KafkaConsumer
import json
import joblib
import pandas as pd

# Load trained model
model = joblib.load("../models/random_forest_model.pkl")

# Kafka consumer
consumer = KafkaConsumer(
    "titanic_passengers",
    bootstrap_servers="kafka:9092",
    value_deserializer=lambda x: json.loads(x.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True
)

print("🟢 Listening for passenger data...")

for message in consumer:
    passenger = message.value
    df = pd.DataFrame([passenger])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    status = "Survived" if prediction == 1 else "Not Survived"

    print("Passenger Data:", passenger)
    print(f"Prediction: {status}, Probability: {probability*100:.2f}%")
    print("-" * 50)
