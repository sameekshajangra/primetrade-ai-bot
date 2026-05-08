import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logging():
    """Sets up logging to both console and bot.log file with rotation."""
    os.makedirs("logs", exist_ok=True)
    
    # Create logger
    logger = logging.getLogger("PrimeTradeAI")
    logger.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # Rotating file handler (1MB max, keep 5 backups)
    file_handler = RotatingFileHandler("logs/bot.log", maxBytes=1024*1024, backupCount=5)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger

logger = setup_logging()
