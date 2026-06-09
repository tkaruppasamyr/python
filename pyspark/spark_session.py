from pyspark.sql import SparkSession


class SparkManager:
    def __init__(self, app_name="MyApp"):
        self.app_name = app_name
        self.spark = None

    def start(self):
        if self.spark is None:
            self.spark = (
                SparkSession.builder
                .master("spark://localhost:7077")
                .appName(self.app_name)
                .config("spark.driver.host", "172.18.0.1")
                .config("spark.driver.bindAddress", "0.0.0.0")
                .config("spark.driver.port", "4050")
                .config("spark.blockManager.port", "4051")
                .config(
                    "spark.driver.extraJavaOptions",
                    "-Djava.security.manager=allow"
                )
                .config(
                    "spark.executor.extraJavaOptions",
                    "-Djava.security.manager=allow"
                )
                .getOrCreate()
            )

        return self.spark

    def stop(self):
        if self.spark:
            self.spark.stop()
            self.spark = None