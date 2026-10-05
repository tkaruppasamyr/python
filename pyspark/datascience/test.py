from utile.spark_session import SparkManager

spark_manager = SparkManager(app_name="TestApp")
spark = spark_manager.start()

data = [
    (1, "John", 50000),
    (2, "Alice", 70000)
]
columns = ["id","name","salary"]


# Actions

df = spark.createDataFrame(data, columns)
df.show()
df.printSchema()
print("============== Description ===================")
df.describe().show()

# Transformation

df.select("name").show()
df.filter(df.salary > 5000).show()
bonus = df.withColumn("bonus",df.salary * 0.1)
bonus.show()

df.drop("bonus").show()

# print(spark.sparkContext.getConf().get("spark.hadoop.fs.s3a.endpoint"))
# print(spark.sparkContext.getConf().get("spark.hadoop.fs.s3a.access.key"))
# print("Spark:", spark.version)
# print("Spark Master:", spark.sparkContext.master)
# print("Hadoop:", spark.sparkContext._jvm.org.apache.hadoop.util.VersionInfo.getVersion())

spark_manager.stop()