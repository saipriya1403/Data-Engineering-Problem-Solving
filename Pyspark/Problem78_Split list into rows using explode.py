from pyspark.sql import SparkSession
from pyspark.sql.functions import explode

spark = SparkSession.builder.getOrCreate()

data = [("Anu", ["Python", "SQL"]), ("Ravi", ["Spark"])]
df = spark.createDataFrame(data, ["name", "skills"])

df.select("name", explode("skills").alias("skill")).show()
