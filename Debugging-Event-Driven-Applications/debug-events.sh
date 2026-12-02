#!/bin/bash

NAMESPACE=${1:-event-debug-lab}

echo "=== Event-Driven Application Debug Report ==="
echo "Namespace: $NAMESPACE"
echo "Timestamp: $(date)"
echo

echo "=== Resource Status ==="
oc get pingsources,brokers,triggers,ksvc -n $NAMESPACE

echo -e "\n=== Recent Events ==="
oc get events -n $NAMESPACE --sort-by='.lastTimestamp' | tail -10

echo -e "\n=== Warning Events ==="
oc get events -n $NAMESPACE --field-selector type=Warning

echo -e "\n=== Broker Status ==="
oc describe broker -n $NAMESPACE

echo -e "\n=== Trigger Status ==="
oc describe triggers -n $NAMESPACE

echo -e "\n=== Service Status ==="
oc get ksvc -n $NAMESPACE -o wide

echo -e "\n=== Pod Status ==="
oc get pods -n $NAMESPACE

echo -e "\n=== Recent Logs (last 50 lines) ==="
for pod in $(oc get pods -n $NAMESPACE -o name); do
    echo "--- Logs for $pod ---"
    oc logs $pod -n $NAMESPACE --tail=10 2>/dev/null || echo "No logs available"
done

