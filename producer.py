from kafka import KafkaProducer
import json
import time
from faker import Faker
from datetime import datetime

fake = Faker()

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("Sending live user events...\n")

for i in range(20):
    event = {
        "user_id": i + 1,
        "username": fake.user_name(),
        "page": fake.random_element([
            "Home",
            "Products",
            "Cart",
            "Checkout",
            "Profile"
        ]),
        "timestamp": str(datetime.now())
    }

    producer.send("user_logs", event)

    print("Sent:", event)

    time.sleep(1)

producer.flush()

print("\nAll events sent successfully.")