from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")

r = redis.Redis(host=redis_host, port=6379)

@app.route("/")
def home():
    r.incr("counter")
    count = r.get("counter").decode()
    return f"Visits: {count}"

# Liveness Probe
@app.route("/live")
def live():
    return {"status": "alive"}, 200

# Readiness Probe
@app.route("/ready")
def ready():
    try:
        r.ping()
        return {"status": "ready"}, 200
    except Exception:
        return {"status": "redis unavailable"}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)