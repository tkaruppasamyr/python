from utile.spark_session import SparkManager
from pyspark import SparkFiles
from pyspark.sql import functions as F
from pyspark.sql.functions import col, lit, concat




def main():
    try:
        spark_manager = SparkManager(app_name="DataScienceApps")
        spark = spark_manager.start()
        
        
        df = spark.read.csv(
            "s3a://spark-data/file.csv",
            header=True,
            inferSchema=True
        ) 
        df.show()

        print("================= Select with expression / transformation =============")
        df.select(
            "name",
            (F.col("salary") * 1.1).alias("raised_salary"),
            F.upper("department").alias("dept")
        ).show()
        
        print("================= SelectExpr - SQL-style strings =============")
        df.selectExpr("name","salary * 1.1 as raised_salary").show()

        print("================= Practice Transformations =============")
        df.groupBy("department").agg(F.avg("salary").alias("avg_salary")).show()
        df.filter(F.col("experience") > 10).show()
        df.withColumn("senior", F.when(F.col("age") > 10, "Yes").otherwise("No")).show()

        df_2 = spark.read.csv(
            "s3a://spark-data/employee.csv",
            header=True,
            inferSchema=True
        ) 
        df_2.show()

        # df.join(df_2, on="emp_id", how="inner").show() #left, right, outer
                
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
       # Stop the Spark session when done
        spark_manager.stop()


    


if __name__ == "__main__":
    main()