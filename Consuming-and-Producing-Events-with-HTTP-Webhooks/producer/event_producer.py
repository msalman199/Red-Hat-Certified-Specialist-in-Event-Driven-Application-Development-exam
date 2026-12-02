#!/usr/bin/env python3
import json
import logging
import requests
import time
import hashlib
import hmac
from datetime import datetime
from flask import Flask, request, jsonify
from threading import Thread
import uuid

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

WEBHOOK_ENDPOINTS = [
    {
        "name": "primary_consumer",
        "url": "http://localhost:5000/webhook/events",
        "secret": "my-webhook-secret-key",
        "retry_count": 3,
        "timeout": 10
    },
    {
        "name": "secondary_consumer",
        "url": "http://localhost:5001/webhook/events",
        "secret": None,
        "retry_count": 2,
        "timeout": 5
    }
]

EVENT_TEMPLATES = {
    "user_created": {
        "event_type": "user_created",
        "user_id": None,
        "username": None,
        "email": None,
        "created_at": None,
        "source": "user_service"
    },
    "order_placed": {
        "event_type": "order_placed",
        "order_id": None,
        "customer_id": None,
        "amount": None,
        "items": [],
        "source": "order_service"
    },
    "payment_completed": {
        "event_type": "payment_completed",
        "payment_id": None,
        "order_id": None,
        "amount": None,
        "payment_method": None,
        "source": "payment_service"
    },
    "inventory_updated": {
        "event_type": "inventory_updated",
        "product_id": None,
        "quantity": None,
        "operation": None,
        "source": "inventory_service"
    }
}

def generate_signature(payload, secret):
    """Generate HMAC signature for webhook"""
    if not secret:
        return None

    return 'sha256=' + hmac.new(
        secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def send_webhook(endpoint, event_data):
    """Send webhook to a specific endpoint with retry logic"""
    payload = json.dumps(event_data)
    headers = {
        'Content-Type': 'application/json',
        'User-Agent': 'EventProducer/1.0'
    }

    if endpoint.get('secret'):
        signature = generate_signature(payload, endpoint['secret'])
        headers['X-Hub-Signature-256'] = signature

    for attempt in range(endpoint.get('retry_count', 1)):
        try:
            logger.info(f"Sending event to {endpoint['name']} (attempt {attempt + 1})")

            response = requests.post(
                endpoint['url'],
                data=payload,
                headers=headers,
                timeout=endpoint.get('timeout', 10)
            )

            if response.status_code in [200, 201, 202]:
                logger.info(f"Successfully sent event to {endpoint['name']}")
                return True
            else:
                logger.warning(f"Failed to send event to {endpoint['name']}: {response.status_code}")

        except requests.exceptions.RequestException as e:
            logger.error(f"Error sending to {endpoint['name']}: {str(e)}")

        if attempt < endpoint.get('retry_count', 1) - 1:
            time.sleep(2 ** attempt)

    logger.error(f"Failed to send event to {endpoint['name']} after all retries")
    return False

def broadcast_event(event_data):
    """Send event to all configured webhook endpoints"""
    event_data['event_id'] = str(uuid.uuid4())
    event_data['timestamp'] = datetime.now().isoformat()

    logger.info(f"Broadcasting event: {event_data.get('event_type')} (ID: {event_data['event_id']})")

    threads = []
    for endpoint in WEBHOOK_ENDPOINTS:
        thread = Thread(target=send_webhook, args=(endpoint, event_data))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

@app.route('/events/user/create', methods=['POST'])
def create_user_event():
    """Create and broadcast a user creation event"""
    try:
        data = request.get_json()

        required_fields = ['user_id', 'username', 'email']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        event_data = EVENT_TEMPLATES['user_created'].copy()
        event_data.update({
            'user_id': data['user_id'],
            'username': data['username'],
            'email': data['email'],
            'created_at': datetime.now().isoformat()
        })

        if 'profile_data' in data:
            event_data['profile_data'] = data['profile_data']

        broadcast_event(event_data)

        return jsonify({
            "status": "success",
            "message": "User creation event broadcasted",
            "event_id": event_data['event_id']
        }), 201

    except Exception as e:
        logger.error(f"Error creating user event: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/events/order/place', methods=['POST'])
def create_order_event():
    """Create and broadcast an order placement event"""
    try:
        data = request.get_json()

        required_fields = ['order_id', 'customer_id', 'amount']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        event_data = EVENT_TEMPLATES['order_placed'].copy()
        event_data.update({
            'order_id': data['order_id'],
            'customer_id': data['customer_id'],
            'amount': data['amount'],
            'items': data.get('items', [])
        })

        broadcast_event(event_data)

        return jsonify({
            "status": "success",
            "message": "Order placement event broadcasted",
            "event_id": event_data['event_id']
        }), 201

    except Exception as e:
        logger.error(f"Error creating order event: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/events/payment/complete', methods=['POST'])
def create_payment_event():
    """Create and broadcast a payment completion event"""
    try:
        data = request.get_json()

        required_fields = ['payment_id', 'order_id', 'amount', 'payment_method']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        event_data = EVENT_TEMPLATES['payment_completed'].copy()
        event_data.update({
            'payment_id': data['payment_id'],
            'order_id': data['order_id'],
            'amount': data['amount'],
            'payment_method': data['payment_method']
        })

        broadcast_event(event_data)

        return jsonify({
            "status": "success",
            "message": "Payment completion event broadcasted",
            "event_id": event_data['event_id']
        }), 201

    except Exception as e:
        logger.error(f"Error creating payment event: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/events/inventory/update', methods=['POST'])
def create_inventory_event():
    """Create and broadcast an inventory update event"""
    try:
        data = request.get_json()

        required_fields = ['product_id', 'quantity', 'operation']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400

        if data['operation'] not in ['increase', 'decrease']:
            return jsonify({"error": "Operation must be 'increase' or 'decrease'"}), 400

        event_data = EVENT_TEMPLATES['inventory_updated'].copy()
        event_data.update({
            'product_id': data['product_id'],
            'quantity': data['quantity'],
            'operation': data['operation']
        })

        broadcast_event(event_data)

        return jsonify({
            "status": "success",
            "message": "Inventory update event broadcasted",
            "event_id": event_data['event_id']
        }), 201

    except Exception as e:
        logger.error(f"Error creating inventory event: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/config/endpoints', methods=['GET'])
def get_endpoints():
    """Get configured webhook endpoints"""
    endpoints_info = []
    for endpoint in WEBHOOK_ENDPOINTS:
        endpoints_info.append({
            "name": endpoint['name'],
            "url": endpoint['url'],
            "has_secret": bool(endpoint.get('secret')),
            "retry_count": endpoint.get('retry_count', 1),
            "timeout": endpoint.get('timeout', 10)
        })

    return jsonify({"endpoints": endpoints_info})

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "configured_endpoints": len(WEBHOOK_ENDPOINTS)
    })

if __name__ == '__main__':
    logger.info("Starting event producer service...")
    app.run(host='0.0.0.0', port=5002, debug=True)
