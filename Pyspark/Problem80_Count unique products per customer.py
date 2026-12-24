from pyspark.sql import SparkSession
from pyspark.sql.functions import countDistinct

spark = SparkSession.builder.getOrCreate()

data = [("Anu", "Pen"), ("Anu", "Book"), ("Anu", "Pen"), ("Ravi", "Bag")]
df = spark.createDataFrame(data, ["customer", "product"])

result = df.groupBy("customer").agg(
    countDistinct("product").alias("unique_products")
)
result.orderBy("customer").show()
