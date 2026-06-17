
import functools
import inspect #for tracedclass function
from collections.abc import Callable
from typing import Any, TypeVar

from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

from app.config import settings

F = TypeVar("F", bound=Callable[..., Any])



def traced(span_name: str | None = None, attributes: dict | None = None) -> Callable[[F], F]:
    """
    Decorator to wrap a synchronous function in an OpenTelemetry span.

    Usage:
        @traced()
        def my_function():
            ...

        @traced(span_name="custom-name", attributes={"team": "platform"})
        def another_function():
            ...
    """
    def decorator(func: F) -> F:
        if not settings.JAEGER_ENABLE_TRACING:
            return func                              # no-op when tracing is off

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            tracer = trace.get_tracer(func.__module__)
            name = span_name or func.__qualname__

            with tracer.start_as_current_span(name) as span:
                try:
                    if attributes:
                        for k, v in attributes.items():
                            span.set_attribute(k, v)
                    result = func(*args, **kwargs)
                    span.set_status(Status(StatusCode.OK))
                    return result
                except Exception as e:
                    span.set_status(Status(StatusCode.ERROR))
                    span.record_exception(e)
                    raise

        return wrapper
    return decorator



def traced_async(span_name: str | None = None, attributes: dict | None = None) -> Callable[[F], F]:
    """
    Decorator to wrap an async function in an OpenTelemetry span.

    Usage:
        @traced_async()
        async def my_async_function():
            ...
    """
    def decorator(func: F) -> F:
        if not settings.JAEGER_ENABLE_TRACING:
            return func

        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            tracer = trace.get_tracer(func.__module__)
            name = span_name or func.__qualname__

            with tracer.start_as_current_span(name) as span:
                try:
                    if attributes:
                        for k, v in attributes.items():
                            span.set_attribute(k, v)
                    result = await func(*args, **kwargs)
                    span.set_status(Status(StatusCode.OK))
                    return result
                except Exception as e:
                    span.set_status(Status(StatusCode.ERROR))
                    span.record_exception(e)
                    raise

        return wrapper
    return decorator



def traced_class(cls):
    """
    Class decorator — automatically wraps every public method with @traced and @traced_async.

    Usage:
        @traced_class
        class MyService:
            def do_work(self):
                ...
    """
    if not settings.JAEGER_ENABLE_TRACING:
        return cls

    for attr_name, attr_value in cls.__dict__.items():
        if attr_name.startswith("_"):
            continue
        
        if callable(attr_value):
            if inspect.iscoroutinefunction(attr_value):
                setattr(cls, attr_name, traced_async()(attr_value))
            else:
                setattr(cls, attr_name, traced()(attr_value))

    return cls
