from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum

spark = SparkSession.builder \
    .appName("Day72StarSchema") \
    .getOrCreate()

# Step 1: Customer dimension
customer_data = [
    (1, "Anu", "Chennai"),
    (2, "Ravi", "Bangalore"),
    (3, "Priya", "Hyderabad")
]

customer_columns = ["customer_id", "customer_name", "city"]

dim_customer = spark.createDataFrame(
    customer_data, customer_columns
)

# Step 2: Sales fact data
sales_data = [
    (1001, 1, 2, 50000),
    (1002, 2, 3, 500),
    (1003, 1, 1, 12000),
    (1004, 3, 1, 50000),
    (1005, 2, 2, 500)
]

sales_columns = [
    "order_id", "customer_id", "quantity", "price"
]

fact_sales = spark.createDataFrame(
    sales_data, sales_columns
)

# Step 3: Join fact and dimension
joined_df = fact_sales.join(
    dim_customer,
    on="customer_id",
    how="inner"
)

# Step 4: Calculate revenue
result_df = joined_df.withColumn(
    "revenue",
    col("quantity") * col("price")
)

# Step 5: Aggregate customer revenue
final_df = result_df.groupBy(
    "customer_id",
    "customer_name",
    "city"
).agg(
    spark_sum("revenue").alias("total_revenue")
)

# Step 6: Display results
print("Customer-wise Revenue:")
final_df.orderBy(
    col("total_revenue").desc()
).show()

print("Final Schema:")
final_df.printSchema()
