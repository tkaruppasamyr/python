## Installation Pakage

```bash

pip install apache-airflow==3.x.x \
  --constraint https://raw.githubusercontent.com/apache/airflow/constraints-3.x.x/constraints-3.12.txt

```

## using UV 

```bash

uv add apache-airflow==3.3.1 \
  --constraint https://raw.githubusercontent.com/apache/airflow/constraints-3.3.1/constraints-3.12.txt

```




### Actions :

1. show
2. count
3. collect
4. take
5. write

### Lazy transformations:

1. select 
2. filter
3. map
4. group
5. join

## some Learning:

1. RDD vs Dataframe 


| AWS          | Open Source             |
| ------------ | ----------------------- |
| S3           | MinIO                   |
| EMR          | Spark Cluster           |
| Glue Catalog | Hive Metastore          |
| Athena       | Trino                   |
| Lambda       | Airflow / Custom Python |
| CloudWatch   | Prometheus + Grafana    |
| Kinesis      | Kafka                   |
| Redshift     | ClickHouse              |


Docker
├── Spark Master
├── Spark Worker
├── MinIO
├── PostgreSQL
├── Airflow
├── Kafka
├── Trino
└── Superset


Docker
├── Kafka
├── Spark
├── MinIO
├── PostgreSQL
├── Apache Airflow
├── OpenSearch
├── OpenSearch Dashboards
├── Prometheus
└── Grafana






Act as a Senior Data Engineer mentor.

Current setup:
- Docker
- Spark Master
- Spark Worker
- MinIO

Goal:
Learn Data Engineering, PySpark, Airflow, Kafka, AWS concepts, and prepare for interviews.

Requirements:
1. Design a complete open-source architecture.
2. Explain AWS equivalent services.
3. Show data flow from Kafka to Spark to MinIO.
4. Add Airflow orchestration.
5. Add PostgreSQL for metadata/reporting.
6. Add OpenSearch for logs and search.
7. Add Prometheus and Grafana for monitoring.
8. Provide Docker Compose folder structure.
9. Provide learning roadmap from beginner to advanced.
10. Provide interview questions for each technology.

Generate architecture diagrams and implementation steps.


docker pull opensearchproject/opensearch


# claude command propmpt

```plaintext

Continuing a project. Context:

STACK
- React + Vite frontend (file upload UI)
- FastAPI backend, SQLAlchemy, Python 3.14 in venv (some libs lag on 3.14)
- Kafka 3-node KRaft cluster in Docker (combined broker+controller,
  host ports 29092/39092/49092, internal 19092), Kafka UI on 8080
- MinIO as s3a object store
- Apache Airflow 3.x (standalone, port 8081)
- PySpark jobs reading from s3a://spark-data/

PIPELINE (working end to end)
React upload -> FastAPI stores to MinIO + DB row -> produces to Kafka topic
'file_upload_status' -> standalone consumer process -> triggers Airflow DAG
via REST (/api/v2/dags/{id}/dagRuns) -> SparkSubmitOperator runs PySpark job

DECISIONS ALREADY MADE
- Kafka producer created once in FastAPI lifespan, injected via
  Depends(get_kafka) reading request.app.state
- flush() only on shutdown, never per-request
- Consumer is a separate process, NOT inside FastAPI
- Deterministic dag_run_id for idempotent triggers (409 = already ran)
- Manual offset commit after successful Airflow trigger
- Repos: frontend / backend (API + consumer) / data (DAGs + Spark jobs)

WHAT I WANT TO DISCUSS
[fill this in — e.g. "rethink the health-check / dependency-verification
layer", "outbox pattern for DB+Kafka consistency", "how to structure the
Spark job module"]

CONSTRAINTS
- Local dev on Ubuntu, everything in Docker Compose
- Solo/small team, want something maintainable not enterprise-heavy

Ask me questions before proposing a design. I care about the reasoning,
not the code.

```


## Using terminal set java versions

1. configure java version

```bash
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$JAVA_HOME/bin:$PATH
```

2. check java version

```bash
java -version
```