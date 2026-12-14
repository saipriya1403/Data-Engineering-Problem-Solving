from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Day70UpdateDetection") \
    .getOrCreate()

# Source: Latest employee records
source_data = [
    (101, "Anu", 55000),
    (102, "Ravi", 45000),
    (103, "Priya", 65000)
]

columns = ["emp_id", "name", "salary"]

source_df = spark.createDataFrame(source_data, columns)

# Target: Previously loaded records
target_data = [
    (101, "Anu", 50000),
    (102, "Ravi", 45000),
    (104, "Kiran", 60000)
]

target_df = spark.createDataFrame(target_data, columns)

# Step 1: Find updated employees
updated_df = source_df.alias("s").join(
    target_df.alias("t"),
    col("s.emp_id") == col("t.emp_id"),
    "inner"
).filter(
    (col("s.salary") != col("t.salary")) |
    (col("s.name") != col("t.name"))
).select(
    col("s.emp_id"),
    col("s.name"),
    col("s.salary")
)

# Step 2: Find new employees
new_df = source_df.join(
    target_df,
    on="emp_id",
    how="left_anti"
)

print("Updated Employees:")
updated_df.show()

print("New Employees:")
new_df.show()
