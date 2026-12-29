import os
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)
LATEST_TELEMETRY = {}
COMMANDS = []

@app.get("/")
def index():
    return send_from_directory(".", "index.html")

@app.post("/api/telemetry")
def post_telemetry():
    global LATEST_TELEMETRY
    LATEST_TELEMETRY = request.get_json(force=True, silent=True) or {}
    return jsonify({"ok": True})

@app.get("/api/telemetry")
def get_telemetry():
    return jsonify(LATEST_TELEMETRY)

@app.get("/api/commands")
def get_commands():
    items = list(COMMANDS)
    COMMANDS.clear()
    return jsonify({"commands": items})

@app.post("/api/commands")
def post_command():
    cmd = request.get_json(force=True, silent=True) or {}
    COMMANDS.append(cmd)
    return jsonify({"queued": len(COMMANDS)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))