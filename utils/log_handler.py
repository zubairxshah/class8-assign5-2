import logging
import os

# Configure logging
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    filename=f"{log_dir}/customer_support.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_event(message: str):
    """Log an event to the file."""
    logging.info(message)