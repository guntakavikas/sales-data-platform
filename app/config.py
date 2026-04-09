import os
from dotenv import load_dotenv

load_dotenv()

INPUT_FILE_PATH = os.getenv("INPUT_FILE_PATH", "data/sales_input.json")
OUTPUT_REPORT_PATH = os.getenv("OUTPUT_REPORT_PATH", "output/sales_report.txt")
LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", "output/app.log")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///sales.db")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")