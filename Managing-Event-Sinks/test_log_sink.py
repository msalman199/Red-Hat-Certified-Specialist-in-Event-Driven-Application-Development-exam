#!/usr/bin/env python3
from log_sink import EventLogSink

def main():
    log_sink = EventLogSink()

    test_events = [
        ("user", {"user_id": 1001, "action": "login", "ip": "192.168.1.100"}),
        ("user", {"user_id": 1002, "action": "logout", "ip": "192.168.1.101"}),
        ("order", {"order_id": "ORD-123", "customer_id": 2001, "amount": 99.99}),
        ("order", {"order_id": "ORD-124", "customer_id": 2002, "amount": 149.50}),
        ("system", {"level": "ERROR", "message": "Database connection failed", "component": "auth-service"})
    ]

    print("Testing file-based log sink...")

    for event_type, event_data in test_events:
        log_sink.log_event(event_type, event_data)

    print("\nLog sink statistics:")
    stats = log_sink.get_log_stats()
    for event_type, count in stats.items():
        print(f"  {event_type}: {count} events")

if __name__ == "__main__":
    main()
