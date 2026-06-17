
import json

from fastapi import FastAPI, Request
from opentelemetry import trace
from opentelemetry.context import attach, detach
from opentelemetry.propagate import extract
from opentelemetry.trace import Status, StatusCode
from starlette.middleware.base import BaseHTTPMiddleware

from app.config import settings

SENSITIVE_PATTERNS = {
    "password",
    "secret",
    "token",
    "key",
    "authorization",
    "cookie",
    "api_key",
}


async def tracing_middleware(request: Request, call_next):
    """Create a server span for every request and propagate incoming trace context."""
    # Extract trace context from incoming headers (e.g. from an upstream service)
    ctx = extract(request.headers)
    token = attach(ctx)

    try:
        with trace.get_tracer(__name__).start_as_current_span(
            f"{request.method} {request.url.path}",
            context=ctx,
            kind=trace.SpanKind.SERVER,
        ) as span:
            # ── Request attributes ───────────────────────────
            span.set_attribute("http.method", request.method)
            span.set_attribute("http.url", str(request.url))
            span.set_attribute("http.route", request.url.path)
            span.set_attribute("http.scheme", request.url.scheme)

            if "user-agent" in request.headers:
                span.set_attribute("user_agent.original", request.headers["user-agent"])

            # Query params (sanitised)
            query_params = dict(request.query_params)
            if query_params:
                sanitized = {
                    k: "[REDACTED]" if _is_sensitive(k) else v
                    for k, v in query_params.items()
                }
                span.set_attribute("http.query_params", str(sanitized))

            # Request body for mutating methods
            if request.method in ("POST", "PUT", "PATCH"):
                await _attach_request_body(request, span)

            # ── Call the actual endpoint ─────────────────────
            try:
                response = await call_next(request)
                span.set_attribute("http.status_code", response.status_code)
                if response.status_code >= 400:
                    span.set_status(Status(StatusCode.ERROR))
                return response
            except Exception as e:
                span.set_status(Status(StatusCode.ERROR))
                span.record_exception(e)
                span.set_attribute("error.type", e.__class__.__name__)
                span.set_attribute("error.message", str(e))
                raise
    finally:
        detach(token)



async def _attach_request_body(request: Request, span) -> None:
    """Attempt to read and attach the request body to the span."""
    try:
        body_bytes = await request.body()
        if request.headers.get("content-type") == "application/json":
            try:
                body_json = json.loads(body_bytes)
                span.set_attribute("http.request.body", str(_sanitize_dict(body_json)))
            except json.JSONDecodeError:
                span.set_attribute("http.request.body.size", len(body_bytes))
        else:
            span.set_attribute("http.request.body.size", len(body_bytes))
    except Exception as e:
        span.set_attribute("http.request.body.error", str(e))
        span.record_exception(e)


def _is_sensitive(key: str) -> bool:
    return any(p in key.lower() for p in SENSITIVE_PATTERNS)


def _sanitize_dict(data: dict) -> dict:
    """Recursively redact sensitive keys."""
    result = {}
    for k, v in data.items():
        if _is_sensitive(k):
            result[k] = "[REDACTED]"
        elif isinstance(v, dict):
            result[k] = _sanitize_dict(v)
        elif isinstance(v, list):
            result[k] = [_sanitize_dict(i) if isinstance(i, dict) else i for i in v]
        else:
            result[k] = v
    return result


def setup_middlewares(app: FastAPI) -> None:
    """Register middlewares. Call this once during app startup."""
    if settings.JAEGER_ENABLE_TRACING:
        app.add_middleware(BaseHTTPMiddleware, dispatch=tracing_middleware)