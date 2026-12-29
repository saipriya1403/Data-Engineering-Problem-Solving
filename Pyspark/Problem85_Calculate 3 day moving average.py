from pyspark.sql import SparkSession
from pyspark.sql.functions import avg
from pyspark.sql.window import Window

spark = SparkSession.builder.getOrCreate()

data = [(1, 100), (2, 200), (3, 300), (4, 400)]
df = spark.createDataFrame(data, ["day", "sales"])

window = Window.orderBy("day").rowsBetween(-2, 0)

df.withColumn("moving_avg", avg("sales").over(window)).show()
