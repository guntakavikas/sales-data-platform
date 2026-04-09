import os
from app.logger_config import setup_logger

logger = setup_logger(__name__)


def generate_store_report(sales_by_store: dict, output_path: str) -> None:
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    lines = [
        "Sales Report",
        "============",
        "",
        "Total Sales Per Store",
        "---------------------",
    ]

    for store, total in sales_by_store.items():
        lines.append(f"{store}: {total:.2f}")

    report_content = "\n".join(lines)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(report_content)

    logger.info(f"Report saved to {output_path}")