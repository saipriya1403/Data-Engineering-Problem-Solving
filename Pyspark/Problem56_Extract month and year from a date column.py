from pyspark.sql import SparkSession
from pyspark.sql.functions import month, year, col

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "2026-01-15", 5000),
    (102, "2026-02-20", 3000),
    (103, "2026-03-10", 7000),
    (104, "2026-01-25", 2000)
]

df = spark.createDataFrame(
    data,
    ["order_id", "order_date", "amount"]
)

df.show()

from pyspark.sql.functions import month, year, col

result = (
    df.withColumn("order_date", col("order_date").cast("date"))
      .withColumn("order_month", month(col("order_date")))
      .withColumn("order_year", year(col("order_date")))
)

result.show()
