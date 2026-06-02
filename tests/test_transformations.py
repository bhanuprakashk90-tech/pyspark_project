import pytest
from pyspark.sql import Row
from src.transformations import drop_duplicates, fill_nulls, rename_columns, add_ingestion_timestamp


def test_drop_duplicates(spark):
    data = [Row(id=1, name="Alice"), Row(id=1, name="Alice"), Row(id=2, name="Bob")]
    df = spark.createDataFrame(data)
    result = drop_duplicates(df)
    assert result.count() == 2


def test_fill_nulls(spark):
    data = [Row(id=1, value=None), Row(id=2, value=42)]
    df = spark.createDataFrame(data)
    result = fill_nulls(df, 0, subset=["value"])
    rows = {r.id: r.value for r in result.collect()}
    assert rows[1] == 0
    assert rows[2] == 42


def test_rename_columns(spark):
    data = [Row(old_col=1)]
    df = spark.createDataFrame(data)
    result = rename_columns(df, {"old_col": "new_col"})
    assert "new_col" in result.columns
    assert "old_col" not in result.columns


def test_add_ingestion_timestamp(spark):
    data = [Row(id=1)]
    df = spark.createDataFrame(data)
    result = add_ingestion_timestamp(df)
    assert "ingestion_timestamp" in result.columns
