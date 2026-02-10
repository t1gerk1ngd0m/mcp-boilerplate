import logging
import sys
from pathlib import Path
from datetime import datetime

def setup_logging(log_dir: str = "logs", log_level: int = logging.INFO) -> None:
    """
    Sets up logging configuration.

    Args:
        log_dir (str): Directory where log files will be stored.
        log_level (int): Logging level (e.g., logging.INFO, logging.DEBUG).
    """
    # Create log directory if it doesn't exist
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    # Create a timestamped log file name
    log_filename = datetime.now().strftime("log_%Y%m%d_%H%M%S.log")
    log_filepath = Path(log_dir) / log_filename

    # Configure logging
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_filepath),
            logging.StreamHandler(sys.stdout)
        ]
    )

    logging.info(f"Logging initialized. Log file: {log_filepath}")
