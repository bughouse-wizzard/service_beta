from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/inventory/<item_id>', methods=['GET'])
def get_inventory(item_id):
    # Simulating a database lookup
    # In a real app, this would query a DB
    return jsonify({
        "item_id": item_id,
        "available_qty": 5  # Changed from stock to available_qty
    })

@app.route('/order', methods=['POST'])
def create_order():
    """
    Create a new order.
    Reads available_qty from inventory instead of stock.
    """
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    item_id = data.get('item_id')
    quantity = data.get('quantity')
    
    if not item_id or not quantity:
        return jsonify({"error": "Missing item_id or quantity"}), 400
    
    # In a real app, we would check inventory using available_qty
    # For now, simulate inventory check
    inventory_response = {
        "item_id": item_id,
        "available_qty": 10  # Simulated available quantity
    }
    
    available_qty = inventory_response.get('available_qty', 0)
    
    if quantity > available_qty:
        return jsonify({
            "error": f"Insufficient available quantity. Requested: {quantity}, Available: {available_qty}"
        }), 400
    
    # Process order (simulated)
    order_id = f"ORD-{item_id}-{hash(str(data)) % 10000:04d}"
    
    return jsonify({
        "order_id": order_id,
        "item_id": item_id,
        "quantity": quantity,
        "status": "created",
        "message": f"Order created successfully. Used available_qty: {available_qty}"
    }), 201

if __name__ == '__main__':
    app.run(port=5002)
