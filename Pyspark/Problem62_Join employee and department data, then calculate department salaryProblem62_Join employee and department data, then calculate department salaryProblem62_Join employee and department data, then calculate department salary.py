from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder.getOrCreate()

employees_data = [
    (101, "Priya", 10, 60000),
    (102, "Arun", 20, 45000),
    (103, "Kiran", 10, 70000),
    (104, "Meena", 30, 50000),
    (105, "Ravi", 20, 55000)
]

employees = spark.createDataFrame(
    employees_data,
    ["emp_id", "emp_name", "dept_id", "salary"]
)
departments_data = [
    (10, "IT"),
    (20, "HR"),
    (30, "Finance")
]

departments = spark.createDataFrame(
    departments_data,
    ["dept_id", "dept_name"]
)
joined_df = employees.join(
    departments,
    on="dept_id",
    how="inner"
)

joined_df.show()

department_salary = joined_df.groupBy(
    "dept_name"
).agg(
    sum("salary").alias("total_salary")
)

department_salary.show()
