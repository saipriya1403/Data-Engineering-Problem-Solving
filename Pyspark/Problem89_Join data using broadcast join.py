from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder.getOrCreate()

orders = spark.createDataFrame(
    [(1, "IN"), (2, "US"), (3, "IN")], ["order_id", "code"])

countries = spark.createDataFrame(
    [("IN", "India"), ("US", "United States")], ["code", "country"])

result = orders.join(broadcast(countries), "code", "left")
result.select("order_id", "country").orderBy("order_id").show()
