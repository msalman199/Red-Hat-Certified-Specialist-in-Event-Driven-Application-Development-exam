#!/usr/bin/env python3

from flask import Flask, request, jsonify
from datetime import datetime, timezone
import re

app = Flask(__name__)

# In-memory store for received events (use a database in production)
received_events = []

REQUIRED_ATTRIBUTES = ['specversion', 'type', 'source', 'id']


def validate_event(event_dict):
    """Validate that a CloudEvent contains the required attributes."""
    errors = []
    for attr in REQUIRED_ATTRIBUTES:
        if attr not in event_dict or event_dict[attr] in (None, ""):
            errors.append(f"Missing or empty required attribute: {attr}")

    if event_dict.get('specversion') is not None and event_dict.get('specversion') != "1.0":
        errors.append(f"Unsupported specversion: {event_dict.get('specversion')}")

    time_value = event_dict.get('time')
    if time_value is not None:
        pattern = r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$'
        if not re.match(pattern, time_value):
            errors.append("time must be in RFC3339 format")

    return errors


@app.route('/webhook/cloudevents', methods=['POST'])
def receive_cloudevent():
    """Receive a CloudEvent in structured JSON mode via HTTP POST."""
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 415

    event_dict = request.get_json(silent=True)
    if event_dict is None:
        return jsonify({"error": "Request body must be valid JSON"}), 400

    errors = validate_event(event_dict)
    if errors:
        return jsonify({"status": "rejected", "errors": errors}), 400

    stored_event = {
        "specversion": event_dict.get("specversion"),
        "id": event_dict.get("id"),
        "type": event_dict.get("type"),
        "source": event_dict.get("source"),
        "time": event_dict.get("time"),
        "datacontenttype": event_dict.get("datacontenttype"),
        "subject": event_dict.get("subject"),
        "data": event_dict.get("data"),
        "received_at": datetime.now(timezone.utc).isoformat()
    }

    received_events.append(stored_event)

    return jsonify({"status": "accepted", "id": stored_event["id"]}), 201


@app.route('/events', methods=['GET'])
def list_events():
    """Return all received CloudEvents, optionally filtered by type."""
    type_filter = request.args.get('type')

    if type_filter:
        filtered = [e for e in received_events if e.get('type') == type_filter]
        return jsonify({"count": len(filtered), "events": filtered}), 200

    return jsonify({"count": len(received_events), "events": received_events}), 200


@app.route('/events/<event_id>', methods=['GET'])
def get_event(event_id):
    """Return a single stored CloudEvent by its id."""
    for event in received_events:
        if event.get('id') == event_id:
            return jsonify(event), 200

    return jsonify({"error": f"Event with id '{event_id}' not found"}), 404


@app.route('/health', methods=['GET'])
def health():
    """Basic health check endpoint."""
    return jsonify({"status": "ok", "stored_events": len(received_events)}), 200


def main():
    app.run(host='0.0.0.0', port=5000, debug=True)


if __name__ == "__main__":
    main()
