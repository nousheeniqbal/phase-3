import logging
import sys
from .config import settings


def configure_logging():
    """Configure logging for the application based on environment."""
    # Create logger
    logger = logging.getLogger("uvicorn")

    # Set level based on environment
    if settings.environment.lower() == "production":
        logger.setLevel(logging.INFO)
    else:
        logger.setLevel(logging.DEBUG)

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)

    # Create formatter
    if settings.environment.lower() == "production":
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
        )

    handler.setFormatter(formatter)
    logger.addHandler(handler)

    # Also configure uvicorn.access and uvicorn.error loggers
    access_logger = logging.getLogger("uvicorn.access")
    access_logger.handlers = [handler]
    access_logger.setLevel(logger.level)

    error_logger = logging.getLogger("uvicorn.error")
    error_logger.handlers = [handler]
    error_logger.setLevel(logger.level)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.WARNING)  # Prevent too much noise

    # Disable some noisy loggers in production
    if settings.environment.lower() == "production":
        logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

    return logger