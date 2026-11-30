from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/orders', methods=['GET'])
def get_orders():
    orders = [
        {"id": 1, "product_id": 1, "quantity": 2},
        {"id": 2, "product_id": 2, "quantity": 1}
    ]
    return jsonify(orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
