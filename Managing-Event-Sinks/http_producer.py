#!/usr/bin/env python3
import requests
import time
from datetime import datetime

BASE_URL = "http://localhost:3000"

def check_health():
    response = requests.get(f"{BASE_URL}/health")
    response.raise_for_status()
    return response.json()

def send_user_event(payload):
    response = requests.post(f"{BASE_URL}/events/users", json=payload)
    response.raise_for_status()
    print(f"User event sent: {response.json()}")

def send_order_event(payload):
    response = requests.post(f"{BASE_URL}/events/orders", json=payload)
    response.raise_for_status()
    print(f"Order event sent: {response.json()}")

def main():
    health = check_health()
    print(f"HTTP service is healthy: {health}")

    user_events = [
        {"user_id": 1001, "action": "login", "timestamp": datetime.now().isoformat()},
        {"user_id": 1002, "action": "view_product", "timestamp": datetime.now().isoformat()},
        {"user_id": 1003, "action": "purchase", "timestamp": datetime.now().isoformat()}
    ]

    for event in user_events:
        send_user_event(event)
        time.sleep(0.5)

    order_events = [
        {"order_id": "ORD-12345", "customer_id": 2001, "amount": 149.99, "timestamp": datetime.now().isoformat()},
        {"order_id": "ORD-12346", "customer_id": 2002, "amount": 75.50, "timestamp": datetime.now().isoformat()}
    ]

    for event in order_events:
        send_order_event(event)
        time.sleep(0.5)

    print("All HTTP events sent successfully!")

if __name__ == "__main__":
    main()
