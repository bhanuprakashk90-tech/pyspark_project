"""
Entry point for the PySpark application.
"""
from src.spark_session import create_spark_session
from src.transformations import read_csv, write_parquet, drop_duplicates, add_ingestion_timestamp
from src.utils import get_logger

logger = get_logger(__name__)


def run():
    logger.info("Starting PySpark application...")
    spark = create_spark_session(app_name="MyPySparkApp")

    # ----- Example pipeline -----
    # df = read_csv(spark, "data/sample.csv")
    # df = drop_duplicates(df)
    # df = add_ingestion_timestamp(df)
    # write_parquet(df, "data/output/result.parquet")

    logger.info("Application finished successfully.")
    spark.stop()


if __name__ == "__main__":
    run()
