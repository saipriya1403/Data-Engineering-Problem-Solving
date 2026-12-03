from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data1 = [
    (101, "Priya", "Data Engineer"),
    (102, "Arun", "Analyst")
]

columns1 = ["emp_id", "emp_name", "role"]

df1 = spark.createDataFrame(data1, columns1)

data2 = [
    ("Developer", "Kiran", 103),
    ("Tester", "Meena", 104)
]

columns2 = ["role", "emp_name", "emp_id"]

df2 = spark.createDataFrame(data2, columns2)
