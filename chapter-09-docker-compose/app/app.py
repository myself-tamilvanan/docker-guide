# Chapter 09 — Flask + Redis Visit Counter

from flask import Flask
import redis
import os

app = Flask(__name__)

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)


@app.route("/")
def index():
    count = r.incr("hits")
    return f"""
    <html>
    <body style="font-family:Arial;text-align:center;padding:50px">
        <h1>Docker Compose Demo</h1>
        <p>This page has been visited <strong>{count}</strong> times.</p>
        <p>Counter stored in Redis, persists across requests!</p>
        <br><a href="/reset">Reset Counter</a> | <a href="/health">Health Check</a>
    </body>
    </html>
    """


@app.route("/reset")
def reset():
    r.set("hits", 0)
    return "Counter reset! <a href='/'>Go back</a>"


@app.route("/health")
def health():
    return {"status": "ok", "redis": r.ping()}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
