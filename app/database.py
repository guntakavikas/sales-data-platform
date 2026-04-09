from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

from app.config import DATABASE_URL
from app.logger_config import setup_logger
from app.models import Base, Sale

logger = setup_logger(__name__)

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)


def init_db() -> None:
    Base.metadata.create_all(engine)
    logger.info("Database initialized and tables created if they did not exist.")


def insert_sales(records: list[dict]) -> None:
    if not records:
        logger.warning("No valid records to insert into the database.")
        return

    session = SessionLocal()
    try:
        sales_objects = [
            Sale(
                store=record["store"],
                product=record["product"],
                price=record["price"],
                quantity=record["quantity"],
                total_sale=record["total_sale"],
            )
            for record in records
        ]

        session.add_all(sales_objects)
        session.commit()
        logger.info(f"DB insert complete. Inserted {len(sales_objects)} records.")
    except Exception as exc:
        session.rollback()
        logger.exception(f"Database insert failed: {exc}")
        raise
    finally:
        session.close()


def get_sales_by_store(store_name: str) -> list[Sale]:
    session = SessionLocal()
    try:
        stmt = select(Sale).where(Sale.store == store_name)
        results = list(session.scalars(stmt).all())
        logger.info(f"Fetched {len(results)} records for store '{store_name}'.")
        return results
    finally:
        session.close()