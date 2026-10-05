import traceback
from utile.spark_session import SparkManager



try:

    spark_manager = SparkManager(app_name="TestApp_one_2")
    spark = spark_manager.start()


    da = spark.createDataFrame([
        (1, "Alice", 25),
        (2, "Bob", 30),
        (3, "Charlie", 28)
    ], ["id", "name", "age"])

    da.show()
    

except Exception as e:
    print("An error occurred:", str(e))
    traceback.print_exc()

finally:
    # Stop the Spark session when done
    spark_manager.stop()

