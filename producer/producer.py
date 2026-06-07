from kafka import KafkaProducer
import json
import random
import time
import uuid

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

events = [
    "page_view",
    "product_view",
    "add_to_cart",
    "checkout"
]

while True:
    event = {
        "event_id": str(uuid.uuid4()),
        "user_id": f"user_{random.randint(1,100)}",
        "event_name": random.choice(events)
    }

    producer.send("snowplow-events", event)

    print(event)

    time.sleep(1)