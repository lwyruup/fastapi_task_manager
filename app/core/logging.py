import logging
import time
from logging.config import dictConfig
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

def setup_logging() -> None:
    dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "default": {
                    "format": "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                },
                "access": {
                    "format": '%(asctime)s | %(levelname)s | uvicorn.access | %(client_addr)s - "%(request_line)s" %(status_code)s',
                },
            },
            "handlers": {
                "console": {
                    "class": "logging.StreamHandler",
                    "formatter": "default",
                },
                "uvicorn.access": {
                    "class": "logging.StreamHandler",
                    "formatter": "access",
                },
            },
            "loggers": {
                "": {"handlers": ["console"], "level": "INFO"},
                "uvicorn": {"handlers": ["console"], "level": "INFO", "propagate": False},
                "uvicorn.error": {"handlers": ["console"], "level": "INFO", "propagate": False},
                "uvicorn.access": {"handlers": ["uvicorn.access"], "level": "INFO", "propagate": False},
            },
        }
    )

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.logger = logging.getLogger("app.requests")

    async def dispatch(self, request: Request, call_next):
        start = time.time()
        try:
            response = await call_next(request)
            return response
        finally:
            dur_ms = int((time.time() - start) * 1000)
            self.logger.info(
                "%s %s -> %s (%d ms)",
                request.method,
                request.url.path,
                getattr(response, "status_code", "ERR"),
                dur_ms,
            )