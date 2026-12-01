#!/bin/bash

echo "=== Event Sink Lab Test Summary ==="
echo "Generated on: $(date)"
echo ""

echo "1. Kafka Topics Status:"
docker exec kafka kafka-topics --list --bootstrap-server localhost:9092 2>/dev/null \
  || echo "Kafka is not reachable"
echo ""

echo "2. HTTP Service Status:"
curl -s http://localhost:3000/health || echo "HTTP service not responding"
echo ""

echo "3. HTTP Service Event Files:"
HTTP_LOG_DIR="/opt/lab6-event-sinks/http-service/received-events"
if [ -d "$HTTP_LOG_DIR" ]; then
    ls -la "$HTTP_LOG_DIR"
    echo "User events count: $(wc -l < "$HTTP_LOG_DIR/user-events.log" 2>/dev/null || echo 0)"
    echo "Order events count: $(wc -l < "$HTTP_LOG_DIR/order-events.log" 2>/dev/null || echo 0)"
else
    echo "No HTTP service event files found"
fi
echo ""

echo "4. Log Sink Files:"
LOG_SINK_DIR="/opt/lab6-event-sinks/log-sink/event-logs"
if [ -d "$LOG_SINK_DIR" ]; then
    ls -la "$LOG_SINK_DIR"
    for file in "$LOG_SINK_DIR"/*.log; do
        if [ -f "$file" ]; then
            echo "$(basename "$file"): $(wc -l < "$file") events"
        fi
    done
else
    echo "No log sink files found"
fi
echo ""

echo "5. Docker Containers Status:"
docker ps --filter "name=kafka" --filter "name=zookeeper" \
  --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
echo ""

echo "=== Test Summary Complete ==="
