from flask import Flask, request, jsonify
import sys

app = Flask(__name__)

@app.route("/alerts", methods=["POST"])
def alerts():
    data = request.json
    print("=== Gelen Alert ===", file=sys.stdout, flush=True)
    print(data, file=sys.stdout, flush=True)

    # Basit auth örneği: istersen header kontrolü ekle
    # expected = "Bearer my-super-secret-token"
    # if request.headers.get("Authorization") != expected:
    #     return jsonify({"error": "unauthorized"}), 401

    return jsonify({"status": "ok"}), 200

@app.route("/", methods=["GET"])
def health():
    return jsonify({"ok": True}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)