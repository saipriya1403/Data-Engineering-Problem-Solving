from pyspark.sql import SparkSession
from pyspark.sql.functions import substring

spark = SparkSession.builder.getOrCreate()

df = spark.createDataFrame([("Priya",), ("Kiran",)], ["name"])

df.select("name", substring("name", 1, 3).alias("short_name")).show()
