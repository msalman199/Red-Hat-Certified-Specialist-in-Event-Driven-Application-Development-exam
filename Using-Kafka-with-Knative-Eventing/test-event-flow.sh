#!/bin/bash

echo "Testing Kafka to Knative Event Flow..."

# Function to produce test event
produce_event() {
    local topic=$1
    local key=$2
    local message=$3
    
    kubectl exec -n kafka kafka-producer -- /opt/kafka/bin/kafka-console-producer.sh \
        --bootstrap-server my-cluster-kafka-bootstrap:9092 \
        --topic $topic \
        --property "parse.key=true" \
        --property "key.separator=:" << EOF
$key:$message
