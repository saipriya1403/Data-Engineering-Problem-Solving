from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [
    (1, "Arun", "IT", 60000),
    (2, "Priya", "HR", 50000),
    (3, "Rahul", "Finance", 70000)
]

df = spark.createDataFrame(
    data,
    ["EMP_NAME", "Department", "SALARY", "EMP_ID"]
)

result = df.toDF(
    *[column.lower() for column in df.columns]
)

result.show()
