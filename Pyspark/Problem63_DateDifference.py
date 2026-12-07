from pyspark.sql import SparkSession
from pyspark.sql.functions import datediff, to_date, col

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Priya", "2025-01-01", "2025-12-31"),
    (102, "Arun", "2025-03-01", "2025-09-30"),
    (103, "Kiran", "2025-06-01", "2026-06-01")
]

columns = ["emp_id", "emp_name", "joining_date", "exit_date"]

df = spark.createDataFrame(data, columns)

df.show()

df = df.withColumn(
    "joining_date",
    to_date(col("joining_date"))
).withColumn(
    "exit_date",
    to_date(col("exit_date"))
)


result_df = df.withColumn(
    "working_days",
    datediff(col("exit_date"), col("joining_date"))
)

result_df.show()
