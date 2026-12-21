from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [
    (1, "Anu", "IT", 30000),
    (2, "Ravi", "HR", 25000),
    (3, "Priya", "Finance", 40000),
    (4, "Kiran", "IT", 35000)
]

columns = ["emp_id", "name", "department", "salary"]

df = spark.createDataFrame(data, columns)

result = df.select("name", "department")

result.show()
