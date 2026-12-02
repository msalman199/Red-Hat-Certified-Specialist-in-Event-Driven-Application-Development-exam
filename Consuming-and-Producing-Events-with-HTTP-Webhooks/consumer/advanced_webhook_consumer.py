#!/usr/bin/env python3
import json
import logging
import threading
import time
from datetime import datetime
from flask import Flask, request, jsonify
from queue import Queue
import sqlite3

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

event_queue = Queue()

DB_PATH = 'webhook_events.db'

def init_database():
    """Initialize SQLite database for storing events"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            payload TEXT NOT NULL,
            source_ip TEXT,
            received_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            processed BOOLEAN DEFAULT FALSE,
            processing_result TEXT
        )
    ''')

    conn.commit()
    conn.close()

def store_event(event_data, source_ip):
    """Store event in database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO events (event_type, payload, source_ip)
        VALUES (?, ?, ?)
    ''', (
        event_data.get('event_type', 'unknown'),
        json.dumps(event_data),
        source_ip
    ))

    event_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return event_id

def event_processor():
    """Background thread for processing events"""
    while True:
        try:
            if not event_queue.empty():
                event_data = event_queue.get()

                logger.info(f"Processing event: {event_data.get('event_type')}")

                processing_result = process_event_by_type(event_data)

                update_processing_result(event_data.get('db_id'), processing_result)

                event_queue.task_done()
            else:
                time.sleep(1)

        except Exception as e:
            logger.error(f"Error in event processor: {str(e)}")

def process_event_by_type(event_data):
    """Process events based on their type"""
    event_type = event_data.get('event_type')

    processors = {
        'user_created': process_user_event,
        'order_placed': process_order_event,
        'payment_completed': process_payment_event,
        'inventory_updated': process_inventory_event
    }

    processor = processors.get(event_type, process_generic_event)
    return processor(event_data)

def process_user_event(event_data):
    user_id = event_data.get('user_id')
    logger.info(f"Processing user event for user: {user_id}")
    time.sleep(0.1)
    return f"User event processed successfully for user {user_id}"

def process_order_event(event_data):
    order_id = event_data.get('order_id')
    logger.info(f"Processing order event for order: {order_id}")
    time.sleep(0.2)
    return f"Order event processed successfully for order {order_id}"

def process_payment_event(event_data):
    payment_id = event_data.get('payment_id')
    logger.info(f"Processing payment event for payment: {payment_id}")
    time.sleep(0.15)
    return f"Payment event processed successfully for payment {payment_id}"

def process_inventory_event(event_data):
    product_id = event_data.get('product_id')
    logger.info(f"Processing inventory event for product: {product_id}")
    time.sleep(0.1)
    return f"Inventory event processed successfully for product {product_id}"

def process_generic_event(event_data):
    event_type = event_data.get('event_type', 'unknown')
    logger.info(f"Processing generic event: {event_type}")
    return f"Generic event {event_type} processed successfully"

def update_processing_result(event_id, result):
    """Update processing result in database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE events
        SET processed = TRUE, processing_result = ?
        WHERE id = ?
    ''', (result, event_id))

    conn.commit()
    conn.close()

@app.route('/webhook/events', methods=['POST'])
def receive_webhook():
    """Enhanced webhook endpoint with filtering and queuing"""
    try:
        event_data = request.get_json()

        if not event_data:
            return jsonify({"error": "No JSON payload"}), 400

        allowed_events = ['user_created', 'order_placed', 'payment_completed', 'inventory_updated']
        event_type = event_data.get('event_type')

        if event_type not in allowed_events:
            logger.warning(f"Rejected event type: {event_type}")
            return jsonify({"error": "Event type not supported"}), 400

        event_id = store_event(event_data, request.remote_addr)
        event_data['db_id'] = event_id

        event_queue.put(event_data)

        logger.info(f"Queued event {event_id}: {event_type}")

        return jsonify({
            "status": "success",
            "message": "Event queued for processing",
            "event_id": event_id
        }), 202

    except Exception as e:
        logger.error(f"Error receiving webhook: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/events/stats', methods=['GET'])
def get_stats():
    """Get event processing statistics"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM events')
    total_events = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(*) FROM events WHERE processed = TRUE')
    processed_events = cursor.fetchone()[0]

    cursor.execute('SELECT event_type, COUNT(*) FROM events GROUP BY event_type')
    events_by_type = dict(cursor.fetchall())

    conn.close()

    return jsonify({
        "total_events": total_events,
        "processed_events": processed_events,
        "pending_events": total_events - processed_events,
        "queue_size": event_queue.qsize(),
        "events_by_type": events_by_type
    })

@app.route('/events/recent', methods=['GET'])
def get_recent_events():
    """Get recent events"""
    limit = request.args.get('limit', 10, type=int)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, event_type, payload, source_ip, received_at, processed, processing_result
        FROM events
        ORDER BY received_at DESC
        LIMIT ?
    ''', (limit,))

    events = []
    for row in cursor.fetchall():
        events.append({
            "id": row[0],
            "event_type": row[1],
            "payload": json.loads(row[2]),
            "source_ip": row[3],
            "received_at": row[4],
            "processed": bool(row[5]),
            "processing_result": row[6]
        })

    conn.close()

    return jsonify({"events": events})

if __name__ == '__main__':
    init_database()

    processor_thread = threading.Thread(target=event_processor, daemon=True)
    processor_thread.start()

    logger.info("Starting advanced webhook consumer...")
    app.run(host='0.0.0.0', port=5001, debug=True)
