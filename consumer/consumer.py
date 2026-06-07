from kafka import KafkaConsumer
from prometheus_client import Counter
from prometheus_client import start_http_server

import json

event_counter = Counter(
    'snowplow_events_total',
    'Total events',
    ['event_type']
)

start_http_server(8000)

consumer = KafkaConsumer(
    'snowplow-events',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda m: json.loads(m.decode())
)

for msg in consumer:

    event = msg.value

    event_counter.labels(
        event_type=event['event_name']
    ).inc()

    print(event)