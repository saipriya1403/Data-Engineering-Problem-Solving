from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, coalesce, when
)

spark = SparkSession.builder.getOrCreate()

# Target data
target_data = [
    (1, "Anu", "Chennai"),
    (2, "Ravi", "Hyderabad"),
    (3, "Priya", "Bangalore")
]

columns = ["id", "name", "city"]

target_df = spark.createDataFrame(
    target_data, columns
)

# Source data
source_data = [
    (1, "Anu", "Bangalore"),
    (2, "Ravi", "Hyderabad"),
    (4, "Kiran", "Mumbai")
]

source_df = spark.createDataFrame(
    source_data, columns
)

# Full outer join
joined_df = (
    target_df.alias("t")
    .join(
        source_df.alias("s"),
        col("t.id") == col("s.id"),
        "full_outer"
    )
)

# Classify changes
cdc_df = joined_df.select(
    coalesce(
        col("s.id"), col("t.id")
    ).alias("id"),

    coalesce(
        col("s.name"), col("t.name")
    ).alias("name"),

    coalesce(
        col("s.city"), col("t.city")
    ).alias("city"),

    when(col("t.id").isNull(), "INSERT")
    .when(col("s.id").isNull(), "DELETE")
    .when(
        ~col("s.name").eqNullSafe(col("t.name")) |
        ~col("s.city").eqNullSafe(col("t.city")),
        "UPDATE"
    )
    .otherwise("NO CHANGE")
    .alias("change_type")
)

print("CDC Results:")

cdc_df.orderBy("id").show(truncate=False)

# Summary of changes
print("CDC Summary:")

cdc_df.groupBy("change_type").count().show()
