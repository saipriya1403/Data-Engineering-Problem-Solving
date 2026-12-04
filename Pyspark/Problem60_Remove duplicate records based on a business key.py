from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Priya", "IT"),
    (102, "Arun", "HR"),
    (101, "Priya", "IT"),
    (103, "Kiran", "IT"),
    (102, "Arun", "HR")
]

columns = ["emp_id", "emp_name", "department"]

df = spark.createDataFrame(data, columns)

df.show()
cleaned_df = df.dropDuplicates(["emp_id"])

cleaned_df.show()
