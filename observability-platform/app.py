from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor
import time
import random

app = Flask(__name__)

resource = Resource.create({
    "service.name": "flask-observability-demo"
})

provider = TracerProvider(resource=resource)
processor = BatchSpanProcessor(
    OTLPSpanExporter(
        endpoint="tempo.monitoring.svc.cluster.local:4317",
        insecure=True,
    )
)

provider.add_span_processor(processor)
trace.set_tracer_provider(provider)

FlaskInstrumentor().instrument_app(app)

REQUEST_COUNT = Counter(
    "flask_requests_total",
    "Total HTTP Requests",
    ["method", "endpoint", "status"]
)

REQUEST_TIME = Histogram(
    "flask_request_duration_seconds",
    "Request latency"
)


@app.route("/")
@REQUEST_TIME.time()
def home():
    REQUEST_COUNT.labels("GET", "/", "200").inc()
    return jsonify(message="Hello from Kubernetes 🚀")


@app.route("/health")
def health():
    return "OK"


@app.route("/slow")
@REQUEST_TIME.time()
def slow():
    time.sleep(3)
    REQUEST_COUNT.labels("GET", "/slow", "200").inc()
    return jsonify(message="Slow endpoint")


@app.route("/error")
def error():
    REQUEST_COUNT.labels("GET", "/error", "500").inc()
    return jsonify(error="Internal Server Error"), 500


@app.route("/random")
def random_delay():
    delay = random.randint(1, 5)
    time.sleep(delay)
    REQUEST_COUNT.labels("GET", "/random", "200").inc()
    return jsonify(delay=delay)


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
