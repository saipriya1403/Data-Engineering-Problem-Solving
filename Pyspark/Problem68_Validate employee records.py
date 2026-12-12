from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Day68DataValidation") \
    .getOrCreate()

# Step 1: Create sample data
data = [
    (101, "Anu", 50000),
    (102, "Ravi", 45000),
    (None, "Priya", 60000),
    (104, None, 55000),
    (105, "Kiran", -1000),
    (106, "Meena", 0)
]

columns = ["emp_id", "name", "salary"]

df = spark.createDataFrame(data, columns)

print("Original Data:")
df.show()

# Step 2: Identify valid records
valid_df = df.filter(
    col("emp_id").isNotNull() &
    col("name").isNotNull() &
    (col("salary") > 0)
)

# Step 3: Identify invalid records
invalid_df = df.filter(
    col("emp_id").isNull() |
    col("name").isNull() |
    (col("salary") <= 0)
)

print("Valid Records:")
valid_df.show()

print("Invalid Records:")
invalid_df.show()

# Step 4: Count records
print("Valid count:", valid_df.count())
print("Invalid count:", invalid_df.count())
