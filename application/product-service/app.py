import os

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/products', methods=['GET'])
def get_products():
    products = [
        {"id": 1, "name": "Laptop", "price": 70000},
        {"id": 2, "name": "Phone", "price": 30000}
    ]
    return jsonify(products)

if __name__ == "__main__":
    # Debug mode off by default: the debugger + reloader must never be
    # live in a container. Opt in locally with FLASK_DEBUG=1.
    app.run(host="0.0.0.0", port=5001, debug=os.environ.get("FLASK_DEBUG", "0") == "1")
