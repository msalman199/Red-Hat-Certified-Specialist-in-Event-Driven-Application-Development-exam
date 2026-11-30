#!/bin/bash
echo "Generating load to: $SERVICE_URL"
for i in {1..1000}; do
  curl -s $SERVICE_URL > /dev/null
  sleep 0.1
done
