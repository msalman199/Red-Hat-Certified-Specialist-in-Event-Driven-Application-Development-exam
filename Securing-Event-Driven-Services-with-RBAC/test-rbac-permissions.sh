#!/bin/bash

echo "=== Testing Event Developer Permissions ==="
echo "Can create Knative services:"
oc auth can-i create services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-developer -n event-rbac-demo

echo "Can create event sources:"
oc auth can-i create pingsources.sources.knative.dev --as=system:serviceaccount:event-rbac-demo:event-developer -n event-rbac-demo

echo "=== Testing Event Operator Permissions ==="
echo "Can create event sources:"
oc auth can-i create pingsources.sources.knative.dev --as=system:serviceaccount:event-rbac-demo:event-operator -n event-rbac-demo

echo "Can create brokers:"
oc auth can-i create brokers.eventing.knative.dev --as=system:serviceaccount:event-rbac-demo:event-operator -n event-rbac-demo

echo "Can create Knative services:"
oc auth can-i create services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-operator -n event-rbac-demo

echo "=== Testing Event Viewer Permissions ==="
echo "Can view Knative services:"
oc auth can-i get services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-viewer -n event-rbac-demo

echo "Can delete resources:"
oc auth can-i delete services.serving.knative.dev --as=system:serviceaccount:event-rbac-demo:event-viewer -n event-rbac-demo
