import logging
import sys
from datetime import datetime
from typing import Optional

def setup_logging():
    """Setup logging configuration for the application"""

    # Create a custom formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(console_handler)

    # Configure specific loggers
    fastapi_logger = logging.getLogger("uvicorn")
    fastapi_logger.setLevel(logging.INFO)

    # Log initialization
    logging.info(f"Logging initialized at {datetime.now()}")