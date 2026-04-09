from app.ingestion import load_sales_data
from app.logger_config import setup_logger

logger = setup_logger(__name__)


class DataProcessor:
    def __init__(self, input_file_path: str):
        self.input_file_path = input_file_path
        self.valid_records = []
        self.rejected_records = []
        self.unique_stores = set()
        self.sales_by_store = {}
        self.sales_by_product = {}

    def validate_record(self, record: dict) -> tuple[bool, str | None]:
        if "price" not in record:
            return False, "Missing price"
        if "qty" not in record:
            return False, "Missing quantity"
        if record["price"] is None:
            return False, "Price is null"
        if record["qty"] is None:
            return False, "Quantity is null"
        if "store" not in record or not record["store"]:
            return False, "Missing store"
        if "product" not in record or not record["product"]:
            return False, "Missing product"

        return True, None

    def process_records(self, records: list) -> list:
        for record in records:
            is_valid, reason = self.validate_record(record)

            if not is_valid:
                logger.warning(f"Rejected record: {record} | Reason: {reason}")
                self.rejected_records.append({"record": record, "reason": reason})
                continue

            total_sale = record["price"] * record["qty"]

            processed_record = {
                "store": record["store"],
                "product": record["product"],
                "price": record["price"],
                "quantity": record["qty"],
                "total_sale": total_sale,
            }

            self.valid_records.append(processed_record)
            self.unique_stores.add(record["store"])

            self.sales_by_store[record["store"]] = (
                self.sales_by_store.get(record["store"], 0) + total_sale
            )

            self.sales_by_product[record["product"]] = (
                self.sales_by_product.get(record["product"], 0) + total_sale
            )

        logger.info(f"Records processed: {len(records)}")
        logger.info(f"Valid records: {len(self.valid_records)}")
        logger.info(f"Rejected records: {len(self.rejected_records)}")
        logger.info(f"Unique stores: {sorted(self.unique_stores)}")

        return self.valid_records

    def run(self) -> list:
        records = load_sales_data(self.input_file_path)
        return self.process_records(records)
    