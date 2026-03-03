from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)
LOG_FILE = "logs.txt"

@app.route("/")
def home():
    return "Cloud Log API Running"

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

@app.route("/log", methods=["POST"])
def log():
    data = request.json
    timestamp = datetime.datetime.utcnow().isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} - {data}\n")
    return jsonify({"message": "Log saved"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
