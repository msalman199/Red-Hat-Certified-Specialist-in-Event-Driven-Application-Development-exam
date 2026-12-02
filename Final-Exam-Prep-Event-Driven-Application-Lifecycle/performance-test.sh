#!/bin/bash

echo "=== Performance Testing Event-Driven Application ==="

BROKER_URL=$(kubectl get broker order-broker -o jsonpath='{.status.address.url}')
SERVICE_URL=$(kubectl get ksvc order-processor -o jsonpath='{.status.url}')

echo "Broker URL: $BROKER_URL"
echo "Service URL: $SERVICE_URL"

# Test 1: Single event processing time
echo -e "\n1. Testing single event processing..."
start_time=$(date +%s%N)
curl -s "$BROKER_URL" \
  -X POST \
  -H "Ce-Id: perf-test-1" \
  -H "Ce-Specversion: 1.0" \
  -H "Ce-Type: com.example.order.created" \
  -H "Ce-Source: perf-test" \
  -H "Content-Type: application/json" \
  -d '{"order_id": "perf-001", "customer_id": "perf-customer", "total": 1000}'
end_time=$(date +%s%N)
duration=$(( (end_time - start_time) / 1000000 ))
echo "Single event processing time: ${duration}ms"

# Test 2: Burst event processing
echo -e "\n2. Testing burst event processing (10 events)..."
start_time=$(date +%s%N)
for i in {1..10}; do
  curl -s "$BROKER_URL" \
    -X POST \
    -H "Ce-Id: burst-test-$i" \
    -H "Ce-Specversion: 1.0" \
    -H "Ce-Type: com.example.order.created" \
    -H "Ce-Source: burst-test" \
    -H "Content-Type: application/json" \
    -d "{\"order_id\": \"burst-$i\", \"customer_id\": \"burst-customer\", \"total\": $((i * 100))}" &
done
wait
end_time=$(date +%s%N)
duration=$(( (end_time - start_time) / 1000000 ))
echo "Burst processing time (10 events): ${duration}ms"

# Test 3: Check scaling behavior
echo -e "\n3. Monitoring scaling behavior..."
echo "Initial pod count:"
kubectl get pods -l serving.knative.dev/service=order-processor --no-headers | wc -l

echo "Generating sustained load..."
for i in {1..50}; do
  curl -s "$BROKER_URL" \
    -X POST \
    -H "Ce-Id: scale-test-$i" \
    -H "Ce-Specversion: 1.0" \
    -H "Ce-Type: com.example.order.created" \
    -H "Ce-Source: scale-test" \
    -H "Content-Type: application/json" \
    -d "{\"order_id\": \"scale-$i\", \"customer_id\": \"scale-customer\", \"total\": $((i * 50))}" &
  
  if [ $((i % 10)) -eq 0 ]; then
    echo "Sent $i events, current pod count: $(kubectl get pods -l serving.knative.dev/service=order-processor --no-headers | wc -l)"
    sleep 2
  fi
done

wait
echo "Final pod count after load:"
kubectl get pods -l serving.knative.dev/service=order-processor --no-headers | wc -l

echo -e "\n=== Performance Testing Complete ==="
