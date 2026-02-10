from prometheus_client import Counter, Histogram

# Metric Definitions
REQUEST_COUNT = Counter(
    "llm_gateway_requests_total",
    "Total number of requests received",
    ["method", "endpoint", "status_code"]
)

REQUEST_LATENCY = Histogram(
    "llm_gateway_request_latency_seconds",
    "Request latency in seconds",
    ["endpoint"]
)

LLM_PROVIDER_LATENCY = Histogram(
    "llm_provider_latency_seconds",
    "Latency of upstream LLM provider calls",
    ["provider", "model"]
)

TOKEN_USAGE = Counter(
    "llm_token_usage_total",
    "Total tokens used",
    ["model", "type"] # type=prompt|completion
)
