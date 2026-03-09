import logging
import os

LOG_FOLDER = "logs"

if not os.path.exists(LOG_FOLDER):
    os.makedirs(LOG_FOLDER)

LOG_FILE = os.path.join(LOG_FOLDER, "app.log")

def get_logger(name: str):
    """Return a logger with a file handler and proper formatting"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG) 


    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )


    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    
    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger