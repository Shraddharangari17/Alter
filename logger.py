import logging

logging.basicConfig(
    filename="alter_logs.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

def log_info(msg: str):
    logging.info(msg)

def log_error(msg: str):
    logging.error(msg)

