from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "user_logs",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Waiting for events...\n")

for message in consumer:
    print("Received:", message.value)