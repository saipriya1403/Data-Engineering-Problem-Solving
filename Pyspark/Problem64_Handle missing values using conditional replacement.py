from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Priya", "IT", 60000),
    (102, "Arun", None, 45000),
    (103, "Kiran", "HR", None),
    (104, "Meena", None, None)
]

columns = ["emp_id", "emp_name", "department", "salary"]

df = spark.createDataFrame(data, columns)

df.show()


cleaned_df = df.withColumn(
    "department",
    when(
        col("department").isNull(),
        "Not Assigned"
    ).otherwise(col("department"))
).withColumn(
    "salary",
    when(
        col("salary").isNull(),
        0
    ).otherwise(col("salary"))
)

cleaned_df.show()
