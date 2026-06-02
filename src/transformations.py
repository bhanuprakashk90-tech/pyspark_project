from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from pyspark.sql.types import StructType


def read_csv(spark, path: str, schema: StructType = None, header: bool = True) -> DataFrame:
    """Read a CSV file into a DataFrame."""
    reader = spark.read.option("header", header)
    if schema:
        reader = reader.schema(schema)
    else:
        reader = reader.option("inferSchema", "true")
    return reader.csv(path)


def read_parquet(spark, path: str) -> DataFrame:
    """Read a Parquet file into a DataFrame."""
    return spark.read.parquet(path)


def write_parquet(df: DataFrame, path: str, mode: str = "overwrite", partition_by: list = None):
    """Write a DataFrame to Parquet format."""
    writer = df.write.mode(mode)
    if partition_by:
        writer = writer.partitionBy(*partition_by)
    writer.parquet(path)


def drop_duplicates(df: DataFrame, subset: list = None) -> DataFrame:
    """Remove duplicate rows."""
    return df.dropDuplicates(subset)


def fill_nulls(df: DataFrame, fill_value, subset: list = None) -> DataFrame:
    """Fill null values."""
    if subset:
        return df.fillna(fill_value, subset=subset)
    return df.fillna(fill_value)


def rename_columns(df: DataFrame, mapping: dict) -> DataFrame:
    """Rename columns based on a mapping dict."""
    for old_name, new_name in mapping.items():
        df = df.withColumnRenamed(old_name, new_name)
    return df


def add_ingestion_timestamp(df: DataFrame, col_name: str = "ingestion_timestamp") -> DataFrame:
    """Add an ingestion timestamp column."""
    return df.withColumn(col_name, F.current_timestamp())
