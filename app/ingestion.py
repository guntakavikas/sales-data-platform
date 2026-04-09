import json
import os
from app.logger_config import setup_logger

logger = setup_logger(__name__)


def load_sales_data(file_path: str) -> list:
    if not os.path.exists(file_path):
        logger.error(f"Input file not found: {file_path}")
        raise FileNotFoundError(f"Input file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        logger.error(f"Input file is empty: {file_path}")
        raise ValueError(f"Input file is empty: {file_path}")

    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        logger.error(f"Invalid JSON in file {file_path}: {exc}")
        raise ValueError(f"Invalid JSON in file {file_path}") from exc

    if not isinstance(data, list):
        logger.error("Input JSON must be an array of records.")
        raise ValueError("Input JSON must be an array of records.")

    logger.info(f"Loaded {len(data)} records from {file_path}")
    return data