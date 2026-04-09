from app.config import INPUT_FILE_PATH, OUTPUT_REPORT_PATH
from app.database import init_db, insert_sales
from app.logger_config import setup_logger
from app.processor import DataProcessor
from app.reporting import generate_store_report

logger = setup_logger(__name__)


def main() -> None:
    try:
        logger.info("Starting sales data processing pipeline.")

        init_db()

        processor = DataProcessor(INPUT_FILE_PATH)
        valid_records = processor.run()

        insert_sales(valid_records)

        generate_store_report(processor.sales_by_store, OUTPUT_REPORT_PATH)

        logger.info("Pipeline completed successfully.")

    except Exception as exc:
        logger.exception(f"Pipeline failed: {exc}")
        raise


if __name__ == "__main__":
    main()