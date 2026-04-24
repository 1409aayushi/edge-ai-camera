from flask import Flask, request, jsonify

app = Flask(__name__)

data_store = []

@app.route("/")
def home():
    return jsonify({"message": "API running 🚀"})

@app.route("/detect", methods=["POST"])
def detect():
    data = request.json
    data_store.append(data)
    return jsonify({"status": "received"})

@app.route("/logs", methods=["GET"])
def logs():
    return jsonify(data_store)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)