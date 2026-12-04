import os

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
    # Debug mode off by default: the debugger + reloader must never be
    # live in a container. Opt in locally with FLASK_DEBUG=1.
    app.run(host="0.0.0.0", port=5002, debug=os.environ.get("FLASK_DEBUG", "0") == "1")
