from pyspark.sql import SparkSession
from transform import transform_data
from load import load_to_snowflake

# Creating SparkSession
spark = SparkSession.builder \
    .appName('FinancialTransactionsETL') \
    .config("spark.jars.packages", "org.apache.hadoop:hadoop-aws:3.3.1") \
    .getOrCreate()

# Seting S3 credentials 
spark._jsc.hadoopConfiguration().set("fs.s3a.access.key", "DEMO_ACCESS_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.secret.key", "DEMO_SECRET_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.endpoint", "DEMO_ENDPOINT")

# Reading CSV from S3
df = spark.read.csv("s3a://etl-pipeline-project1/creditcard.csv", header=True, inferSchema=True)

# Transforming the data
df_transformed = transform_data(df)

# Loading the data into Snowflake
load_to_snowflake(df_transformed)
