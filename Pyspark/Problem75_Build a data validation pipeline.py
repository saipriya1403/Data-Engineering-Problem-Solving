from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, trim, length, instr,
    when, concat_ws, lit
)

spark = SparkSession.builder.getOrCreate()

# Sample employee data
data = [
    (1, "Anu", 50000, "anu@gmail.com"),
    (2, "Ravi", -1000, "ravi@gmail.com"),
    (None, "Priya", 45000, "priya@gmail.com"),
    (4, "", 30000, "invalid_email"),
    (5, "Kiran", 60000, "kiran@gmail.com")
]

columns = ["id", "name", "salary", "email"]

df = spark.createDataFrame(data, columns)

print("Original employee data:")
df.show()

# Build validation error descriptions
validated_df = df.withColumn(
    "errors",
    concat_ws(
        " | ",
        when(col("id").isNull(), lit("Missing employee ID")),
        when(
            col("name").isNull() | (length(trim(col("name"))) == 0),
            lit("Missing employee name")
        ),
        when(
            col("salary").isNull() | (col("salary") <= 0),
            lit("Invalid salary")
        ),
        when(
            col("email").isNull() | (instr(col("email"), "@") == 0),
            lit("Invalid email")
        )
    )
)

# Classify records
validated_df = validated_df.withColumn(
    "record_status",
    when(col("errors") == "", "VALID")
    .otherwise("INVALID")
)

# Separate valid records
valid_df = validated_df.filter(
    col("record_status") == "VALID"
)

# Separate invalid records
invalid_df = validated_df.filter(
    col("record_status") == "INVALID"
)

print("VALID RECORDS:")
valid_df.show(truncate=False)

print("INVALID RECORDS:")
invalid_df.show(truncate=False)

print("VALIDATION SUMMARY:")
validated_df.groupBy("record_status").count().show()
