from flask import Flask, jsonify, request, abort
from flask_cors import CORS
import uuid
import datetime

app = Flask(__name__)
CORS(app)

# Sample data
products = {
    "p1": {"id": "p1", "name": "T-shirt", "price": 199.0, "stock": 10},
    "p2": {"id": "p2", "name": "Mug", "price": 149.0, "stock": 20},
    "p3": {"id": "p3", "name": "Notebook", "price": 99.0, "stock": 15}
}

orders = {}

@app.route('/products', methods=['GET'])
def list_products():
    return jsonify(list(products.values()))

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json() or {}
    items = data.get('items')
    customer = data.get('customer')
    if not items or not customer:
        return jsonify({'error': 'items and customer required'}), 400

    total = 0
    for it in items:
        pid = it['id']
        qty = int(it.get('qty', 1))
        prod = products.get(pid)
        if not prod:
            abort(404)
        if prod['stock'] < qty:
            return jsonify({'error': f'{pid} out of stock'}), 400
        total += prod['price'] * qty

    # reduce inventory
    for it in items:
        products[it['id']]['stock'] -= it['qty']

    order_id = str(uuid.uuid4())
    orders[order_id] = {
        'id': order_id,
        'items': items,
        'customer': customer,
        'total': total,
        'status': 'processing',
        'created_at': datetime.datetime.utcnow().isoformat()
    }

    return jsonify({'order_id': order_id, 'total': total, 'status': 'processing'})

@app.route('/orders/<oid>', methods=['GET'])
def get_order(oid):
    o = orders.get(oid)
    if not o:
        abort(404)
    return jsonify(o)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
