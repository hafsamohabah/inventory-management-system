
from flask import Flask, jsonify, request
from inventory import inventory

app = Flask(__name__)


# GET: Retrieve all inventory items
@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory), 200


# GET: Retrieve a single inventory item
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    for item in inventory:
        if item['id'] == item_id:
            return jsonify(item), 200

    return jsonify({"error": "Product not found"}), 404


# GET: Search inventory by product name
@app.route('/inventory/search', methods=['GET'])
def search_inventory():
    name = request.args.get('name', '').strip()

    if not name:
        return jsonify({"error": "Search name is required"}), 400

    results = [
        item for item in inventory
        if name.lower() in item['name'].lower()
    ]

    return jsonify(results), 200


# POST: Add a new inventory item
@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid product data"}), 400

    required_fields = [
        'name', 'brand', 'barcode',
        'price', 'quantity', 'category'
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    new_item = {
        "id": max((item['id'] for item in inventory), default=0) + 1,
        "name": data['name'],
        "brand": data['brand'],
        "barcode": data['barcode'],
        "price": data['price'],
        "quantity": data['quantity'],
        "category": data['category']
    }

    inventory.append(new_item)

    return jsonify(new_item), 201


# PATCH: Update an existing inventory item
@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    data = request.get_json()

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "No update data provided"}), 400

    allowed_fields = [
        'name', 'brand', 'barcode',
        'price', 'quantity', 'category'
    ]

    for field in data:
        if field not in allowed_fields:
            return jsonify({"error": f"Invalid field: {field}"}), 400

    for item in inventory:
        if item['id'] == item_id:
            item.update(data)
            return jsonify({
                "message": "Product updated successfully",
                "product": item
            }), 200

    return jsonify({"error": "Product not found"}), 404


# DELETE: Remove an inventory item
@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    for item in inventory:
        if item['id'] == item_id:
            inventory.remove(item)
            return jsonify({
                "message": "Product deleted successfully"
            }), 200

    return jsonify({"error": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
