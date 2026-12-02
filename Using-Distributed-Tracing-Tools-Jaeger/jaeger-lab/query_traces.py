import requests

JAEGER_QUERY_URL = "http://localhost:16686/api/traces"


def get_recent_traces(service_name, limit=20):
    params = {
        'service': service_name,
        'limit': limit,
    }
    response = requests.get(JAEGER_QUERY_URL, params=params)
    response.raise_for_status()
    return response.json()


def summarize(traces_payload):
    traces = traces_payload.get('data', [])
    print(f"Retrieved {len(traces)} traces for order-service")

    for trace in traces:
        trace_id = trace.get('traceID')
        spans = trace.get('spans', [])
        total_duration_ms = max((s.get('startTime', 0) + s.get('duration', 0) for s in spans), default=0)
        has_error = any(
            tag.get('key') == 'error' and tag.get('value') is True
            for span in spans
            for tag in span.get('tags', [])
        )
        print(f"trace={trace_id} spans={len(spans)} error={has_error}")


if __name__ == "__main__":
    payload = get_recent_traces('order-service')
    summarize(payload)
