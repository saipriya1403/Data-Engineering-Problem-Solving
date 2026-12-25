from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.getOrCreate()

data = [("Anu", "anu@gmail.com"), ("Ravi", "ravi@yahoo.com")]
df = spark.createDataFrame(data, ["name", "email"])

df.filter(col("email").endswith("@gmail.com")).show()
