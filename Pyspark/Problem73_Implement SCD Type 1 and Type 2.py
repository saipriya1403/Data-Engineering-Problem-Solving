from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, coalesce, lit, when
)
from pyspark.sql.types import (
    StructType, StructField, IntegerType, StringType,
    DateType, BooleanType
)
from datetime import date

spark = SparkSession.builder.getOrCreate()

# Target customer dimension
target_data = [
    (1, "Anu", "Chennai"),
    (2, "Ravi", "Hyderabad")
]

target_columns = ["customer_id", "name", "city"]

target_df = spark.createDataFrame(
    target_data, target_columns
)

# Incoming source records
source_data = [
    (1, "Anu", "Bangalore"),
    (2, "Ravi", "Hyderabad"),
    (3, "Priya", "Chennai")
]

source_columns = ["customer_id", "name", "city"]

source_df = spark.createDataFrame(
    source_data, source_columns
)

# ---------------------------
# SCD TYPE 1
# ---------------------------

type1_df = (
    target_df.alias("t")
    .join(
        source_df.alias("s"),
        col("t.customer_id") == col("s.customer_id"),
        "full_outer"
    )
    .select(
        coalesce(
            col("s.customer_id"), col("t.customer_id")
        ).alias("customer_id"),
        coalesce(col("s.name"), col("t.name")).alias("name"),
        coalesce(col("s.city"), col("t.city")).alias("city")
    )
)

print("SCD TYPE 1 - Latest customer data")
type1_df.orderBy("customer_id").show()


# ---------------------------
# SCD TYPE 2
# ---------------------------

target_schema = StructType([
    StructField("customer_id", IntegerType(), False),
    StructField("name", StringType(), True),
    StructField("city", StringType(), True),
    StructField("effective_from", DateType(), True),
    StructField("effective_to", DateType(), True),
    StructField("is_current", BooleanType(), True)
])

history_data = [
    (1, "Anu", "Chennai", date(2026, 1, 1),
     date(9999, 12, 31), True),
    (2, "Ravi", "Hyderabad", date(2026, 1, 1),
     date(9999, 12, 31), True)
]

history_df = spark.createDataFrame(
    history_data, target_schema
)

# Join current dimension records with source
joined_df = (
    history_df.filter(col("is_current") == True).alias("t")
    .join(
        source_df.alias("s"),
        col("t.customer_id") == col("s.customer_id"),
        "inner"
    )
)

# Find changed existing customers
changed_df = joined_df.filter(
    (col("t.name") != col("s.name")) |
    (col("t.city") != col("s.city"))
)

# Expire old versions
old_versions = changed_df.select(
    col("t.customer_id").alias("customer_id"),
    col("t.name").alias("name"),
    col("t.city").alias("city"),
    col("t.effective_from").alias("effective_from"),
    lit(date(2026, 12, 17)).cast("date").alias("effective_to"),
    lit(False).alias("is_current")
)

# Create new versions for changed customers
new_changed_versions = changed_df.select(
    col("s.customer_id").alias("customer_id"),
    col("s.name").alias("name"),
    col("s.city").alias("city"),
    lit(date(2026, 12, 17)).cast("date").alias("effective_from"),
    lit(date(9999, 12, 31)).cast("date").alias("effective_to"),
    lit(True).alias("is_current")
)

# Find new customers not already in target
new_customers = (
    source_df.alias("s")
    .join(
        history_df.select("customer_id").distinct().alias("t"),
        col("s.customer_id") == col("t.customer_id"),
        "left_anti"
    )
    .select(
        col("s.customer_id").alias("customer_id"),
        col("s.name").alias("name"),
        col("s.city").alias("city"),
        lit(date(2026, 12, 17)).cast("date").alias("effective_from"),
        lit(date(9999, 12, 31)).cast("date").alias("effective_to"),
        lit(True).alias("is_current")
    )
)

# Retain unchanged historical records
changed_ids = changed_df.select(
    col("t.customer_id").alias("customer_id")
)

unchanged_versions = (
    history_df.alias("t")
    .join(
        changed_ids.alias("c"),
        col("t.customer_id") == col("c.customer_id"),
        "left_anti"
    )
)

# Combine old, new, and unchanged records
type2_df = (
    unchanged_versions
    .unionByName(old_versions)
    .unionByName(new_changed_versions)
    .unionByName(new_customers)
)

print("SCD TYPE 2 - Customer history")
type2_df.orderBy(
    "customer_id", "effective_from"
).show(truncate=False)
