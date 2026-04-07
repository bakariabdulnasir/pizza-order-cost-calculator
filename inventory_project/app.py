from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

inventory = []
current_id = 1

# -----------------------
# Helper: Fetch from OpenFoodFacts
# -----------------------
def fetch_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    if data["status"] != 1:
        return None

    product = data["product"]

    return {
        "product_name": product.get("product_name", "Unknown"),
        "brands": product.get("brands", "Unknown"),
        "ingredients": product.get("ingredients_text", "N/A")
    }

# -----------------------
# GET all items
# -----------------------
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)

# -----------------------
# GET single item
# -----------------------
@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item)

# -----------------------
# POST add item
# -----------------------
@app.route("/inventory", methods=["POST"])
def add_item():
    global current_id

    data = request.get_json()
    barcode = data.get("barcode")

    product_data = fetch_product(barcode)

    if not product_data:
        return jsonify({"error": "Product not found"}), 404

    new_item = {
        "id": current_id,
        "product_name": product_data["product_name"],
        "brands": product_data["brands"],
        "ingredients": product_data["ingredients"],
        "price": data.get("price"),
        "stock": data.get("stock"),
        "barcode": barcode
    }

    inventory.append(new_item)
    current_id += 1

    return jsonify(new_item), 201

# -----------------------
# PATCH update item
# -----------------------
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    data = request.get_json()

    item = next((i for i in inventory if i["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    item["price"] = data.get("price", item["price"])
    item["stock"] = data.get("stock", item["stock"])

    return jsonify(item)

# -----------------------
# DELETE item
# -----------------------
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    global inventory

    inventory = [i for i in inventory if i["id"] != item_id]

    return jsonify({"message": "Item deleted"})

# -----------------------
if __name__ == "__main__":
    app.run(debug=True)