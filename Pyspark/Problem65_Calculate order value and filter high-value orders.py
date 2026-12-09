from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Laptop", 2, 40000),
    (102, "Mouse", 5, 500),
    (103, "Keyboard", 3, 1500),
    (104, "Monitor", 2, 12000),
    (105, "Headphones", 4, 1000)
]

columns = ["order_id", "product", "quantity", "unit_price"]

df = spark.createDataFrame(data, columns)

df.show()

transformed_df = df.withColumn(
    "total_amount",
    col("quantity") * col("unit_price")
)

transformed_df.show()
