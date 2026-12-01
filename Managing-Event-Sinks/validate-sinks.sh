#!/bin/bash

FAILURES=0

echo "Validating Kafka sink..."
if ! docker exec kafka kafka-topics --list --bootstrap-server localhost:9092 | grep -q "user-events"; then
    echo "FAIL: user-events topic not found"
    FAILURES=$((FAILURES + 1))
else
    echo "OK: Kafka topics present"
fi

echo "Validating HTTP sink..."
if ! curl -sf http://localhost:3000/health > /dev/null; then
    echo "FAIL: HTTP service health check failed"
    FAILURES=$((FAILURES + 1))
else
    echo "OK: HTTP service healthy"
fi

echo "Validating log sink..."
if [ ! -d "/opt/lab6-event-sinks/log-sink/event-logs" ] || [ -z "$(ls -A /opt/lab6-event-sinks/log-sink/event-logs 2>/dev/null)" ]; then
    echo "FAIL: log sink directory missing or empty"
    FAILURES=$((FAILURES + 1))
else
    echo "OK: log sink files present"
fi

echo ""
if [ "$FAILURES" -eq 0 ]; then
    echo "All sinks validated successfully."
    exit 0
else
    echo "$FAILURES sink(s) failed validation."
    exit 1
fi
