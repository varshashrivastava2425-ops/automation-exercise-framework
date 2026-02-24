"""Logger configuration for tests"""
import logging
import os
from datetime import datetime
from utils.constants import LOG_DIR, LOG_LEVEL


class LoggerSetup:
    """Configure logging for tests"""

    @staticmethod
    def setup_logger(name: str, log_dir: str = LOG_DIR) -> logging.Logger:
        """Setup logger with file and console handlers"""

        # Create logs directory
        os.makedirs(log_dir, exist_ok=True)

        # Create logger
        logger = logging.getLogger(name)
        logger.setLevel(LOG_LEVEL)

        # Avoid duplicate handlers
        if logger.hasHandlers():
            return logger

        # Log file name with timestamp
        log_file = os.path.join(log_dir, f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")

        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger


# Create default logger
logger = LoggerSetup.setup_logger(__name__)