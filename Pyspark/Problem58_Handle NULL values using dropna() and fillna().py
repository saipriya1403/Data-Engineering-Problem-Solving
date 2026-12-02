from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.getOrCreate()

data = [
    (1, "Arun", 60000),
    (2, None, 50000),
    (3, "Priya", None),
    (4, "Rahul", 70000),
    (5, "Divya", None)
]

df = spark.createDataFrame(
    data,
    ["emp_id", "emp_name", "salary"]
)

df.show()

result = (
    df.dropna(subset=["emp_name"])
      .fillna({"salary": 0})
)

result.show()
