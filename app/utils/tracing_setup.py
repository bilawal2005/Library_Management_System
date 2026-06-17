
import logging

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.instrumentation.logging import LoggingInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.asyncio import AsyncioInstrumentor

from app.config import Settings
from app.database import engine

logger = logging.getLogger(__name__)

def init_tracer(settings: Settings) -> None:
    """Initialize OpenTelemetry tracing with Jaeger exporter."""

    if not settings.JAEGER_ENABLE_TRACING:
        logger.info("Jaeger tracing is disabled. Skipping tracer setup.")
        return

    if isinstance(trace.get_tracer_provider(), TracerProvider):
        logger.warning("Tracer provider is already initialized. Skipping tracer setup.")
        return
    try:
        exporter_kwargs: dict = {"endpoint": settings.JAEGER_ENDPOINT}
        metadata = settings.get_basic_auth_metadata()
        if metadata:
            exporter_kwargs["insecure"] = True  # OTLP gRPC exporter uses "insecure" flag for Basic Auth
            exporter_kwargs["headers"] = metadata
            logger.info("jaeger: using Basic Auth for Jaeger exporter")
        else:
            logger.info("jaeger: no Basic Auth credentials provided for Jaeger exporter")

        resource = Resource.create({
            "service.name": settings.OTEL_SERVICE_NAME,
            "deployment.environment": settings.OTEL_DEPLOYMENT_ENVIRONMENT,
        })
        trace_provider = TracerProvider(resource=resource)
        trace_provider.add_span_processor(
            BatchSpanProcessor(
                OTLPSpanExporter(**exporter_kwargs),
                schedule_delay_millis=1000,  # Flush spans every second
                max_export_batch_size=100,    # Export up to 100 spans at a time
                export_timeout_millis=10000,   # Timeout if export takes longer than 10 seconds
            )
        )
        trace.set_tracer_provider(trace_provider)

        HTTPXClientInstrumentor().instrument()
        FastAPIInstrumentor().instrument()
        LoggingInstrumentor().instrument(set_logging_format=True)
        RequestsInstrumentor().instrument()
        SQLAlchemyInstrumentor().instrument(engine=engine)
        AsyncioInstrumentor().instrument()

        logger.info(
            "Opentelemetry initialized -- exporting to %s as '%s'",
            settings.JAEGER_ENDPOINT,
            settings.OTEL_SERVICE_NAME
        )
        
    except Exception as e:
        logger.exception("Failed to initialize opentelemetry")
        raise


def emit_diagnostic_span(settings: Settings) -> None:
    """Send a diagnostic span on startup to verify tracing is working."""
    try:
        tracer = trace.get_tracer(__name__)
        with tracer.start_as_current_span("startup_diagnostic_span") as span:
            span.set_attribute("diagnostic.endpoint", settings.JAEGER_ENDPOINT)
        
        provider = trace.get_tracer_provider()
        if hasattr(provider, "force_flush"):
            provider.force_flush(timeout_millis=3000)  # Ensure the span is sent immediately
            logger.debug("Diagnostic span flushed successfully")
    except Exception:
        logger.warning("Failed to emit diagnostic span",exc_info=True)