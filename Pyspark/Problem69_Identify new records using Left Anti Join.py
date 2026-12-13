from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Day69IncrementalLoad") \
    .getOrCreate()

# Source data
source_data = [
    (101, "Anu", 50000),
    (102, "Ravi", 45000),
    (103, "Priya", 60000),
    (104, "Kiran", 55000)
]

source_columns = ["emp_id", "name", "salary"]

source_df = spark.createDataFrame(
    source_data,
    source_columns
)

# Target data: already loaded employees
target_data = [
    (101, "Anu", 50000),
    (102, "Ravi", 45000)
]

target_df = spark.createDataFrame(
    target_data,
    source_columns
)

print("Source Data:")
source_df.show()

print("Target Data:")
target_df.show()

# Identify new employees
new_records = source_df.join(
    target_df,
    on="emp_id",
    how="left_anti"
)

print("New Records:")
new_records.show()

print("New Record Count:", new_records.count())
