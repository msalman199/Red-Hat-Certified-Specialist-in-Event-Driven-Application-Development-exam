#!/bin/bash

echo "=== Event-Driven Application Troubleshooting ==="

echo "1. Checking Knative Service Status..."
kubectl get ksvc order-processor -o wide

echo -e "\n2. Checking Pod Status..."
kubectl get pods -l serving.knative.dev/service=order-processor

echo -e "\n3. Checking Service Logs..."
kubectl logs -l serving.knative.dev/service=order-processor --tail=50

echo -e "\n4. Checking Broker Status..."
kubectl get broker order-broker -o yaml

echo -e "\n5. Checking Triggers..."
kubectl get triggers -o wide

echo -e "\n6. Checking Event Sources..."
kubectl get kafkasource order-events-source 2>/dev/null || echo "No Kafka source found"

echo -e "\n7. Testing Service Endpoint..."
SERVICE_URL=$(kubectl get ksvc order-processor -o jsonpath='{.status.url}')
echo "Service URL: $SERVICE_URL"

if [ ! -z "$SERVICE_URL" ]; then
    echo "Testing health endpoint..."
    curl -s "$SERVICE_URL/health" || echo "Health check failed"
fi

echo -e "\n8. Checking Autoscaling Metrics..."
kubectl get hpa -l serving.knative.dev/service=order-processor 2>/dev/null || echo "No HPA found"

echo -e "\n9. Checking Events..."
kubectl get events --sort-by=.metadata.creationTimestamp | tail -10

echo -e "\n=== Troubleshooting Complete ==="
