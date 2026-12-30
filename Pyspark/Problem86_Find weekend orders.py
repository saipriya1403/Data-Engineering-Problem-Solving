from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, dayofweek

spark = SparkSession.builder.getOrCreate()

data = [(1, "2026-01-03"), (2, "2026-01-04"), (3, "2026-01-05")]
df = spark.createDataFrame(data, ["order_id", "order_date"])

df = df.withColumn("order_date", to_date("order_date"))
df.filter(dayofweek(col("order_date")).isin(1, 7)).show()
