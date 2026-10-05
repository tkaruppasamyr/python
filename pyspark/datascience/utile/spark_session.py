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
                .config("spark.driver.host", "172.19.0.1")
                .config("spark.driver.bindAddress", "0.0.0.0")
                .config("spark.driver.port", "4050")
                .config("spark.blockManager.port", "4051")
                .config("spark.driver.extraJavaOptions","-Djava.security.manager=allow")
                .config("spark.executor.extraJavaOptions","-Djava.security.manager=allow")
                #add delta configs
                # .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
                # .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
                # hardware configurations
                .config("spark.executor.cores", "1")
                .config("spark.executor.memory", "1g")
                .config("spark.driver.memory", "1g")
                .config("spark.cores.max", "2")
                .config("spark.sql.shuffle.partitions", "2")
                # Use host.docker.internal — workers resolve this to your host machine
                .config("spark.hadoop.fs.s3a.endpoint", "http://172.18.0.2:9000")
                # .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000")
                # .config("spark.hadoop.fs.s3a.endpoint", "http://host.docker.internal:9000")
                .config("spark.hadoop.fs.s3a.access.key", "CRRW7b3F2tkPtB50On54")
                .config("spark.hadoop.fs.s3a.secret.key", "YgCqvWEtCSQglNozwdCI4FLw0Ob9Bgr25VxZl75s")
                .config("spark.hadoop.fs.s3a.path.style.access", "true")
                .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
                .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
                .config("spark.hadoop.fs.s3a.aws.credentials.provider",
                        "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider")

                # ✅ Fix for "60s" NumberFormatException
                .config("spark.hadoop.fs.s3a.threads.keepalivetime", "60")
                .config("spark.hadoop.fs.s3a.connection.timeout", "200000")
                .config("spark.hadoop.fs.s3a.connection.establish.timeout", "5000")

                .config("spark.jars.packages",
                        "org.apache.hadoop:hadoop-aws:3.4.2,"
                        )

                .getOrCreate()
            )

        return self.spark

    def stop(self):
        if self.spark:
            self.spark.stop()
            self.spark = None

# spark = (
#     SparkSession.builder
#     .master("local[*]")
#     .appName("test")
#     .config(
#         "spark.jars.packages",
#         "org.apache.hadoop:hadoop-aws:3.4.2"
#     )
#     .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000")
#     .config("spark.hadoop.fs.s3a.access.key", "YOUR_ACCESS_KEY")
#     .config("spark.hadoop.fs.s3a.secret.key", "YOUR_SECRET_KEY")
#     .config("spark.hadoop.fs.s3a.path.style.access", "true")
#     .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
#     .getOrCreate()
# )