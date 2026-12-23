from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [("Laptop", "Jan", 5), ("Laptop", "Feb", 3),
        ("Mouse", "Jan", 10), ("Mouse", "Feb", 8)]
df = spark.createDataFrame(data, ["product", "month", "quantity"])

result = df.groupBy("product").pivot("month", ["Jan", "Feb"]).sum("quantity")
result.orderBy("product").show()
