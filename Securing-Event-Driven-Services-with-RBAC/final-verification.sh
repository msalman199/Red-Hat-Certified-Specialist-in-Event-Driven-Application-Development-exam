#!/bin/bash

echo "=== Final RBAC Verification ==="

# Test 1: Developer can create services but not event sources
echo "Test 1: Developer permissions"
if oc auth can-i create services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-developer -n event-rbac-demo; then
    echo "✓ Developer can create Knative services"
else
    echo "✗ Developer cannot create Knative services"
fi

if ! oc auth can-i create pingsources.sources.knative.dev --as=system:serviceaccount:event-rbac-demo:event-developer -n event-rbac-demo; then
    echo "✓ Developer correctly denied event source creation"
else
    echo "✗ Developer incorrectly allowed event source creation"
fi

# Test 2: Operator can create event sources
echo -e "\nTest 2: Operator permissions"
if oc auth can-i create pingsources.sources.knative.dev --as=system:serviceaccount:event-rbac-demo:event-operator -n event-rbac-demo; then
    echo "✓ Operator can create event sources"
else
    echo "✗ Operator cannot create event sources"
fi

# Test 3: Viewer has read-only access
echo -e "\nTest 3: Viewer permissions"
if oc auth can-i get services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-viewer -n event-rbac-demo; then
    echo "✓ Viewer can read Knative services"
else
    echo "✗ Viewer cannot read Knative services"
fi

if ! oc auth can-i delete services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-viewer -n event-rbac-demo; then
    echo "✓ Viewer correctly denied delete permissions"
else
    echo "✗ Viewer incorrectly allowed delete permissions"
fi

# Test 4: Check if resources were created successfully
echo -e "\nTest 4: Resource verification"
echo "Knative Services:"
oc get services.serving.knative.dev -n event-rbac-demo

echo -e "\nEvent Sources:"
oc get pingsources.sources.knative.dev -n event-rbac-demo

echo -e "\nBrokers:"
oc get brokers.eventing.knative.dev -n event-rbac-demo

echo -e "\nTriggers:"
oc get triggers.eventing.knative.dev -n event-rbac-demo

echo -e "\n=== Verification Complete ==="
