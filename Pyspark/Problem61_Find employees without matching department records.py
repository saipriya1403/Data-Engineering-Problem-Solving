from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

employees_data = [
    (101, "Priya", 10),
    (102, "Arun", 20),
    (103, "Kiran", 30),
    (104, "Meena", 40)
]

employees = spark.createDataFrame(
    employees_data,
    ["emp_id", "emp_name", "dept_id"]
)

employees.show()

departments_data = [
    (10, "IT"),
    (20, "HR"),
    (30, "Finance")
]

departments = spark.createDataFrame(
    departments_data,
    ["dept_id", "dept_name"]
)

departments.show()

unmatched_employees = employees.join(
    departments,
    on="dept_id",
    how="left_anti"
)

unmatched_employees.show()

