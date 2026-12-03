import os
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="")
SCRIPT_URL = os.environ["SCRIPT_URL"]
@app.get("/")
def index():
    return send_from_directory("static", "index.html")

@app.get("/api/users")
def get_users():
    return jsonify(requests.get(SCRIPT_URL, timeout=20).json())

@app.post("/api/users")
def add_user():
    r = requests.post(SCRIPT_URL, json=request.get_json(), timeout=20)
    return jsonify(r.json())