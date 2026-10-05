from datascience.utile.spark_session import SparkManager
from pyspark import SparkFiles
from pyspark.sql import functions as F
from pyspark.sql.functions import col, lit, concat
from pyspark.ml.feature import VectorAssembler,StringIndexer
from pyspark.ml.classification import LogisticRegression
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import BinaryClassificationEvaluator

def main():
    try:
        spark_manager = SparkManager(app_name="DataScienceApps")
        spark = spark_manager.start()
        
        
        df = spark.read.csv(
            "s3a://spark-data/file.csv",
            header=True,
            inferSchema=True
        ) 

        # Ml Pipeline
        dept_idx = StringIndexer(inputCol="department", outputCol="dept_index")
        label_idx = StringIndexer(inputCol="attrition", outputCol="label")
        assembler = VectorAssembler(inputCols=["age", "salary", "experience", "dept_index"], outputCol="features")
        lr = LogisticRegression(featuresCol="features", labelCol="label")
        pipeline = Pipeline(stages=[dept_idx, label_idx, assembler, lr])

        # split, train, predictions
        train_df, test_df = df.randomSplit([0.8, 0.2], seed=42)
        model = pipeline.fit(train_df)
        preds=model.transform(test_df)
        preds.select("features", "label", "prediction", "probability").show()

        # Evaluate the model
        evaluator = BinaryClassificationEvaluator(labelCol="label")
        accuracy = evaluator.evaluate(preds)
        print("AUC:", accuracy)        
                
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
       # Stop the Spark session when done
        spark_manager.stop()
   

if __name__ == "__main__":
    main()