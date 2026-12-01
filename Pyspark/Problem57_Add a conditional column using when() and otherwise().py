from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = SparkSession.builder.getOrCreate()

data = [
    (1, "Arun", 80000),
    (2, "Priya", 60000),
    (3, "Rahul", 45000),
    (4, "Divya", 75000),
    (5, "Kumar", 35000)
]

df = spark.createDataFrame(
    data,
    ["emp_id", "emp_name", "salary"]
)

df.show()

from pyspark.sql.functions import col, when

result = df.withColumn(
    "salary_category",
    when(col("salary") >= 70000, "High")
    .when(col("salary") >= 50000, "Medium")
    .otherwise("Low")
)

result.show()
