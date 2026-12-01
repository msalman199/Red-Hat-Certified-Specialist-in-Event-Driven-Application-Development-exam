#!/usr/bin/env python3
import json
from kafka import KafkaConsumer

def main():
    consumer = KafkaConsumer(
        'user-events', 'order-events', 'system-logs',
        bootstrap_servers=['localhost:9092'],
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        group_id='event-sink-test-group',
        auto_offset_reset='earliest',
        consumer_timeout_ms=8000
    )

    counts = {"user-events": 0, "order-events": 0, "system-logs": 0}

    for message in consumer:
        counts[message.topic] += 1
        print(f"Topic={message.topic} Partition={message.partition} Offset={message.offset} Value={message.value}")

    consumer.close()
    print("\nMessage counts per topic:")
    for topic, count in counts.items():
        print(f"  {topic}: {count}")

if __name__ == "__main__":
    main()
