from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum

spark = SparkSession.builder \
    .appName("Day71ETLPipeline") \
    .getOrCreate()

# EXTRACT: Create incoming data
data = [
    (101, "Laptop", 2, 50000),
    (102, "Mouse", 3, 500),
    (103, "Keyboard", 0, 1000),
    (104, "Monitor", 2, 12000),
    (105, "Tablet", 1, -500)
]

columns = ["order_id", "product", "quantity", "price"]

source_df = spark.createDataFrame(data, columns)

print("SOURCE DATA")
source_df.show()

# TRANSFORM + VALIDATE: Keep valid records
clean_df = source_df.filter(
    (col("quantity") > 0) &
    (col("price") > 0)
)

# Calculate total amount
transformed_df = clean_df.withColumn(
    "total_amount",
    col("quantity") * col("price")
)

print("CLEAN DATA")
transformed_df.show()

# LOAD-READY SUMMARY
summary_df = transformed_df.groupBy(
    "product"
).agg(
    spark_sum("total_amount").alias("total_revenue")
)

print("FINAL SALES SUMMARY")
summary_df.show()

# Validation counts
print("Source count:", source_df.count())
print("Valid count:", transformed_df.count())
print("Rejected count:", source_df.count() - transformed_df.count())
