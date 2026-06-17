
import logging
from opentelemetry import trace


class TraceContextFilter(logging.Filter):

    def filter(self, record):
        span = trace.get_current_span()

        if span and span.get_span_context().is_valid:
            ctx = span.get_span_context()

            record.trace_id = format(
                ctx.trace_id,
                "032x"
            )

            record.span_id = format(
                ctx.span_id,
                "016x"
            )

        else:
            record.trace_id = "0" * 32
            record.span_id = "0" * 16

        return True