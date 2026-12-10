from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    sum,
    avg,
    count,
    round
)

spark = SparkSession.builder.getOrCreate()

data = [
    (101, "Priya", "IT", 60000),
    (102, "Arun", "HR", 45000),
    (103, "Kiran", "IT", 75000),
    (104, "Meena", "HR", 50000),
    (105, "Ravi", "Finance", 80000),
    (106, "Divya", "IT", 65000)
]

columns = ["emp_id", "emp_name", "department", "salary"]

df = spark.createDataFrame(data, columns)

df.show()


department_summary = df.groupBy(
    "department"
).agg(
    sum("salary").alias("total_salary"),
    round(avg("salary"), 2).alias("average_salary"),
    count("emp_id").alias("employee_count")
)

department_summary.show()
