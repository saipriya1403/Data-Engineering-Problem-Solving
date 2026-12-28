from pyspark.sql import SparkSession
from pyspark.sql.functions import greatest

spark = SparkSession.builder.getOrCreate()

df = spark.createDataFrame([("Anu", 70, 85), ("Ravi", 90, 65)],
                           ["name", "maths", "science"])

df.select("name", greatest("maths", "science").alias("highest")).show()
