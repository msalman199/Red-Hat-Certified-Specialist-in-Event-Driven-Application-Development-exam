#!/usr/bin/env python3
import json
import time
import random
from kafka import KafkaProducer
from datetime import datetime

class EventProducer:
    def __init__(self, bootstrap_servers=None):
        if bootstrap_servers is None:
            bootstrap_servers = ['localhost:9092']
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            key_serializer=lambda k: k.encode('utf-8') if k else None
        )

    def produce_user_event(self, user_id, action):
        event = {
            "user_id": user_id,
            "action": action,
            "timestamp": datetime.now().isoformat(),
            "session_id": f"session_{random.randint(1000, 9999)}"
        }
        self.producer.send('user-events', key=str(user_id), value=event)
        print(f"Sent user event: {json.dumps(event)}")
        return event

    def produce_order_event(self, order_id, customer_id, amount):
        event = {
            "order_id": order_id,
            "customer_id": customer_id,
            "amount": amount,
            "status": "created",
            "timestamp": datetime.now().isoformat()
        }
        self.producer.send('order-events', key=str(order_id), value=event)
        print(f"Sent order event: {json.dumps(event)}")
        return event

    def produce_system_log(self, level, message, component):
        event = {
            "level": level,
            "message": message,
            "component": component,
            "timestamp": datetime.now().isoformat()
        }
        self.producer.send('system-logs', key=component, value=event)
        print(f"Sent system log: {json.dumps(event)}")
        return event

    def close(self):
        self.producer.flush()
        self.producer.close()

def main():
    producer = EventProducer()

    try:
        for i in range(3):
            user_id = random.randint(1001, 1010)
            action = random.choice(["login", "logout", "view_product", "purchase"])
            producer.produce_user_event(user_id, action)
            time.sleep(1)

        for i in range(3):
            order_id = f"ORD-{random.randint(10000, 99999)}"
            customer_id = random.randint(2001, 2010)
            amount = round(random.uniform(10.0, 500.0), 2)
            producer.produce_order_event(order_id, customer_id, amount)
            time.sleep(1)

        for i in range(3):
            level = random.choice(["INFO", "WARN", "ERROR"])
            component = random.choice(["auth-service", "order-service", "payment-service"])
            message = random.choice(["Service started", "High memory usage", "Request processed"])
            producer.produce_system_log(level, message, component)
            time.sleep(1)

        print("All events produced successfully!")

    except Exception as e:
        print(f"Error producing events: {e}")
    finally:
        producer.close()

if __name__ == "__main__":
    main()
