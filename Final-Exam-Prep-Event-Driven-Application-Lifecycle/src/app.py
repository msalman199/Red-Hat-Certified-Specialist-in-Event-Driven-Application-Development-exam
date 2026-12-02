import json
import os
from flask import Flask, request, jsonify
from cloudevents.http import from_http
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route('/', methods=['POST'])
def handle_event():
    try:
        # Parse CloudEvent
        event = from_http(request.headers, request.get_data())
        
        # Log event details
        app.logger.info(f"Received event: {event['type']}")
        app.logger.info(f"Event data: {event.data}")
        
        # Process different event types
        if event['type'] == 'com.example.order.created':
            return process_order_created(event.data)
        elif event['type'] == 'com.example.order.updated':
            return process_order_updated(event.data)
        else:
            app.logger.warning(f"Unknown event type: {event['type']}")
            return jsonify({"status": "ignored"}), 200
            
    except Exception as e:
        app.logger.error(f"Error processing event: {str(e)}")
        return jsonify({"error": str(e)}), 500

def process_order_created(data):
    """Process order creation event"""
    order_id = data.get('order_id')
    customer_id = data.get('customer_id')
    total = data.get('total', 0)
    
    app.logger.info(f"Processing new order {order_id} for customer {customer_id}")
    
    # Simulate order processing logic
    if total > 1000:
        # Send high-value order notification
        app.logger.info(f"High-value order detected: ${total}")
    
    return jsonify({
        "status": "processed",
        "order_id": order_id,
        "action": "order_created"
    }), 200

def process_order_updated(data):
    """Process order update event"""
    order_id = data.get('order_id')
    status = data.get('status')
    
    app.logger.info(f"Order {order_id} status updated to {status}")
    
    return jsonify({
        "status": "processed",
        "order_id": order_id,
        "action": "order_updated"
    }), 200

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
