#!/bin/bash
echo "=== RBAC Audit Report ==="
echo "Service Accounts in event-rbac-demo:"
oc get serviceaccounts -n event-rbac-demo

echo -e "\nRole Bindings:"
oc get rolebindings -n event-rbac-demo

echo -e "\nCluster Role Bindings (filtered):"
oc get clusterrolebindings | grep event-rbac-demo

echo -e "\nUnused Service Accounts (no role bindings):"
# Add logic to find unused service accounts
