from pyspark.sql import SparkSession
from pyspark.sql.functions import round, col

spark = SparkSession.builder.getOrCreate()

data = [("Pen", 10.456), ("Book", 80.123)]
df = spark.createDataFrame(data, ["item", "price"])

df.withColumn("rounded_price", round(col("price"), 2)).show()
