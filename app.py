from flask import Flask, request, jsonify
import os

app = Flask(__name__)

DASHBOARD_FILE = "dashboard.html"

@app.route("/save", methods=["POST"])
def save():
    data = request.get_json()
    if not data or "html" not in data:
        return jsonify({"error": "No html field in request body"}), 400

    with open(DASHBOARD_FILE, "w") as f:
        f.write(data["html"])

    base_url = os.environ.get("RENDER_EXTERNAL_URL", "http://localhost:5000")
    return jsonify({"url": f"{base_url}/dashboard"})


@app.route("/dashboard", methods=["GET"])
def dashboard():
    if not os.path.exists(DASHBOARD_FILE):
        return "No dashboard generated yet. POST to /save first.", 404

    with open(DASHBOARD_FILE, "r") as f:
        html = f.read()

    return html, 200, {"Content-Type": "text/html"}


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
