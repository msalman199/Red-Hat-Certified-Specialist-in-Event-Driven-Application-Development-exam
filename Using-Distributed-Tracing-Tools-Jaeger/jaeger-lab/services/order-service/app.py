from flask import Flask, request, jsonify
import requests
import time
import random
from jaeger_client import Config
import opentracing

app = Flask(__name__)

config = Config(
    config={
        'sampler': {'type': 'const', 'param': 1},
        'logging': True,
        'local_agent': {
            'reporting_host': 'localhost',
            'reporting_port': 6831,
        },
    },
    service_name='order-service',
    validate=True,
)
tracer = config.initialize_tracer()
opentracing.set_global_tracer(tracer)


@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "order-service"})


@app.route('/order', methods=['POST'])
def create_order():
    with tracer.start_span('create_order') as span:
        span.set_tag('component', 'order-service')
        span.set_tag('http.method', 'POST')
        span.set_tag('http.url', '/order')

        order_data = request.get_json()
        order_id = random.randint(1000, 9999)

        span.set_tag('order.id', order_id)
        span.set_tag('order.items_count', len(order_data.get('items', [])))

        time.sleep(0.1)

        inventory_result = check_inventory(order_data.get('items', []), span)

        if not inventory_result.get('available'):
            span.set_tag('error', True)
            span.log_kv({'event': 'inventory_unavailable', 'order_id': order_id})
            return jsonify({"error": "Items not available",
                             "unavailable_items": inventory_result.get('unavailable_items', [])}), 400

        span.log_kv({'event': 'order_created', 'order_id': order_id})
        return jsonify({
            "order_id": order_id,
            "status": "created",
            "total": order_data.get('total', 0),
        })


def check_inventory(items, parent_span):
    with tracer.start_span('check_inventory_call', child_of=parent_span) as span:
        span.set_tag('component', 'order-service')
        span.set_tag('operation', 'inventory_check')

        headers = {}
        tracer.inject(span, opentracing.Format.HTTP_HEADERS, headers)

        try:
            response = requests.post(
                'http://localhost:5002/check',
                json={'items': items},
                headers=headers,
                timeout=5,
            )
            result = response.json()
            span.set_tag('inventory.available', result.get('available', False))
            return result
        except requests.exceptions.RequestException as e:
            span.set_tag('error', True)
            span.log_kv({'event': 'inventory_service_error', 'error': str(e)})
            return {'available': False, 'unavailable_items': []}
@app.route('/order', methods=['POST'])
def create_order():
    with tracer.start_span('create_order') as span:
        span.set_tag('component', 'order-service')
        span.set_tag('http.method', 'POST')
        span.set_tag('http.url', '/order')

        order_data = request.get_json()
        order_id = random.randint(1000, 9999)
        customer_id = order_data.get('customer_id', 'anonymous')

        span.set_tag('order.id', order_id)
        span.set_tag('order.items_count', len(order_data.get('items', [])))
        span.set_baggage_item('customer.id', str(customer_id))

        time.sleep(0.1)

        inventory_result = check_inventory(order_data.get('items', []), span)

        if not inventory_result.get('available'):
            span.set_tag('error', True)
            span.log_kv({'event': 'inventory_unavailable', 'order_id': order_id})
            return jsonify({"error": "Items not available",
                             "unavailable_items": inventory_result.get('unavailable_items', [])}), 400

        span.log_kv({'event': 'order_created', 'order_id': order_id})
        return jsonify({
            "order_id": order_id,
            "status": "created",
            "total": order_data.get('total', 0),
        })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
