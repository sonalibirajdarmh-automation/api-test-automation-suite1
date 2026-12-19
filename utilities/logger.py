import logging
import os

def get_logger():
    logger = logging.getLogger("ATAS")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log_path = os.path.join(project_root, "reports", "atas.log")

        handler = logging.FileHandler(log_path)
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
logger = get_logger()

logger.info("ATAS project started")
logger.warning("This is a warning message")
logger.error("This is an error message")