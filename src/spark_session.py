from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "PySparkApp", master: str = "local[*]") -> SparkSession:
    """Create and return a Spark session."""
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master(master)
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN")
    return spark
