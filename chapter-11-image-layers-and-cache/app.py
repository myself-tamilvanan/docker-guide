# Chapter 11 — Layer Cache Demo App
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Chapter 11 - Layer Cache Demo</h1><p>Modify this file and rebuild to see cache behavior.</p>"

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
