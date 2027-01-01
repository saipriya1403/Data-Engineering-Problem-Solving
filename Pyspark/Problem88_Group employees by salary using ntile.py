from pyspark.sql import SparkSession
from pyspark.sql.functions import ntile, col
from pyspark.sql.window import Window

spark = SparkSession.builder.getOrCreate()

data = [("Anu", 80000), ("Ravi", 60000), ("Priya", 50000), ("Kiran", 30000)]
df = spark.createDataFrame(data, ["name", "salary"])

window = Window.orderBy(col("salary").desc())

df.withColumn("salary_group", ntile(2).over(window)).show()
