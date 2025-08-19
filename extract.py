from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName('FinancialTransactionsETL') \
    .config("spark.jars.packages", "org.apache.hadoop:hadoop-aws:3.3.1") \
    .getOrCreate()

# S3 Credentials
spark._jsc.hadoopConfiguration().set("fs.s3a.access.key", "DEMO_ACCESS_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.secret.key", "DEMO_SECRET_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.endpoint", "DEMO_ENDPOINT")

# Read the CSV file from S3
df = spark.read.csv("s3a://etl-pipeline-project1/creditcard.csv", header=True, inferSchema=True)
df.show(5)
