#!/usr/bin/env python3
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify
import hashlib
import hmac

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

WEBHOOK_SECRET = "my-webhook-secret-key"

received_events = []

def verify_signature(payload, signature, secret):
    """Verify webhook signature for security"""
    if not signature:
        return False

    expected_signature = 'sha256=' + hmac.new(
        secret.encode('utf-8'),
        payload,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(expected_signature, signature)

@app.route('/webhook/events', methods=['POST'])
def receive_webhook():
    """Main webhook endpoint for receiving events"""
    try:
        payload = request.get_data()
        signature = request.headers.get('X-Hub-Signature-256')

        if signature and not verify_signature(payload, signature, WEBHOOK_SECRET):
            logger.warning("Invalid webhook signature")
            return jsonify({"error": "Invalid signature"}), 401

        event_data = request.get_json()

        if not event_data:
            return jsonify({"error": "No JSON payload"}), 400

        event_data['received_at'] = datetime.now().isoformat()
        event_data['source_ip'] = request.remote_addr

        received_events.append(event_data)

        logger.info(f"Received event: {event_data.get('event_type', 'unknown')} from {event_data.get('source', 'unknown')}")

        process_event(event_data)

        return jsonify({
            "status": "success",
            "message": "Event received and processed",
            "event_id": len(received_events)
        }), 200

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

def process_event(event_data):
    """Process different types of events"""
    event_type = event_data.get('event_type', 'unknown')

    if event_type == 'user_created':
        logger.info(f"Processing user creation: {event_data.get('user_id')}")
    elif event_type == 'order_placed':
        logger.info(f"Processing order: {event_data.get('order_id')}")
    elif event_type == 'payment_completed':
        logger.info(f"Processing payment: {event_data.get('payment_id')}")
    else:
        logger.info(f"Processing generic event: {event_type}")

@app.route('/webhook/events', methods=['GET'])
def list_events():
    """Endpoint to view received events"""
    return jsonify({
        "total_events": len(received_events),
        "events": received_events[-10:]
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "events_received": len(received_events)
    })

if __name__ == '__main__':
    logger.info("Starting webhook receiver server...")
    app.run(host='0.0.0.0', port=5000, debug=True)
