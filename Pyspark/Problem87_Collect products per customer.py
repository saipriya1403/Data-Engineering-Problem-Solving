from pyspark.sql import SparkSession
from pyspark.sql.functions import collect_set, sort_array

spark = SparkSession.builder.getOrCreate()

data = [("Anu", "Pen"), ("Anu", "Book"), ("Anu", "Pen"), ("Ravi", "Bag")]
df = spark.createDataFrame(data, ["customer", "product"])

result = df.groupBy("customer").agg(
    sort_array(collect_set("product")).alias("products")
)
result.orderBy("customer").show()
