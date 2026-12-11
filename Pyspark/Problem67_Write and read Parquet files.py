from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Day67DataTransformation") \
    .getOrCreate()

# Step 1: Create sample data
data = [
    (1, "Anu", "IT", 60000),
    (2, "Ravi", "HR", 45000),
    (3, "Priya", "IT", 75000)
]

columns = ["emp_id", "name", "department", "salary"]

df = spark.createDataFrame(data, columns)

# Step 2: Filter employees earning above 50000
filtered_df = df.filter(col("salary") > 50000)

# Step 3: Add a new column
final_df = filtered_df.withColumn(
    "annual_salary",
    col("salary") * 12
)

# Step 4: Display results
final_df.show()

# Step 5: Check schema
final_df.printSchema()

# Step 6: Count records
print("Total employees:", final_df.count())
