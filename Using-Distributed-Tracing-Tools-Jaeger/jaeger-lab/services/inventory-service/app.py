from flask import Flask, request, jsonify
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
    service_name='inventory-service',
    validate=True,
)
tracer = config.initialize_tracer()
opentracing.set_global_tracer(tracer)

INVENTORY = {
    'laptop': 10,
    'mouse': 50,
    'keyboard': 25,
    'monitor': 8,
    'headphones': 30,
}


@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "inventory-service"})


@app.route('/check', methods=['POST'])
def check_inventory():
    span_ctx = tracer.extract(opentracing.Format.HTTP_HEADERS, request.headers)

    with tracer.start_span('check_inventory', child_of=span_ctx) as span:
        span.set_tag('component', 'inventory-service')
        span.set_tag('http.method', 'POST')
        span.set_tag('http.url', '/check')

        data = request.get_json()
        items = data.get('items', [])
        span.set_tag('inventory.items_count', len(items))

        time.sleep(random.uniform(0.05, 0.2))

        all_available = True
        unavailable_items = []

        for item in items:
            item_name = item.get('name', '').lower()
            quantity = item.get('quantity', 1)

            span.log_kv({
                'event': 'checking_item',
                'item': item_name,
                'requested_quantity': quantity,
            })

            available_quantity = INVENTORY.get(item_name, 0)
            if available_quantity < quantity:
                all_available = False
                unavailable_items.append({
                    'name': item_name,
                    'requested': quantity,
                    'available': available_quantity,
                })

        span.set_tag('inventory.all_available', all_available)
        span.log_kv({
            'event': 'inventory_check_complete',
            'available': all_available,
            'unavailable_count': len(unavailable_items),
        })

        return jsonify({
            "available": all_available,
            "unavailable_items": unavailable_items,
        })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
