from flask import Flask
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

# Custom metric: count how many times /hello is called
REQUESTS = Counter("hello_requests_total", "Total Hello requests")

@app.route("/hello")
def hello():
    REQUESTS.inc()
    return "Hello, Prometheus!"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": "text/plain"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
