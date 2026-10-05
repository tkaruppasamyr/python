from datascience.utile.spark_session import SparkManager
from pyspark import SparkFiles

def main():
    try:
        spark_manager = SparkManager(app_name="DataScienceApps")
        spark = spark_manager.start()
        
        
        df = spark.read.csv(
            "s3a://spark-data/employee.csv",
            header=True,
            inferSchema=True
        )      
        df.show()
                
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
       # Stop the Spark session when done
        spark_manager.stop()
   

if __name__ == "__main__":
    main()