# Databricks notebook source
access_key = "YOUR_ACCESS_KEY"
secret_key = "YOUR_SECRET_KEY"

spark.conf.set("fs.s3a.access.key", access_key)
spark.conf.set("fs.s3a.secret.key", secret_key)
spark.conf.set("fs.s3a.endpoint", "s3.ap-south-1.amazonaws.com")

# COMMAND ----------

display(dbutils.fs.ls("/"))

# COMMAND ----------

spark.version

# COMMAND ----------

dbutils.fs.mounts()

# COMMAND ----------

display(dbutils.fs.ls("dbfs:/"))

# COMMAND ----------

df = spark.read.csv(
    "s3a://ujjawal-data-engineering-670467382177-ap-south-1-an/On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv",
    header=True,
    inferSchema=True
)

df.show(5)

# COMMAND ----------

import boto3

print("Boto3 Imported")

# COMMAND ----------

# Q2 - Create S3 Client

import boto3

access_key = "YOUR_ACCESS_KEY"
secret_key = "YOUR_SECRET_KEY"

s3 = boto3.client(
    "s3",
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name="ap-south-1"
)

print("S3 Client Created Successfully")

# COMMAND ----------

# Q3 - List all S3 Buckets

try:
    response = s3.list_buckets()

    print("Buckets in your AWS Account:\n")

    for bucket in response["Buckets"]:
        print(bucket["Name"])

except Exception as e:
    print("Error:", e)

# COMMAND ----------

# Q4 - List files inside the S3 bucket

bucket_name = "ujjawal-data-engineering-670467382177-ap-south-1-an"

response = s3.list_objects_v2(Bucket=bucket_name)

print("Files inside the bucket:\n")

if "Contents" in response:
    for file in response["Contents"]:
        print(file["Key"])
else:
    print("Bucket is empty.")

# COMMAND ----------

import os

print(os.listdir("/tmp"))

# COMMAND ----------

# Q4 - Read CSV file from S3 into Spark DataFrame

import boto3

bucket_name = "ujjawal-data-engineering-670467382177-ap-south-1-an"
file_name = "On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv"

# Download file from S3 to Databricks local storage
s3.download_file(bucket_name, file_name, "/tmp/" + file_name)

print("File Downloaded Successfully")

# Read CSV using Spark
df = spark.read.csv("/tmp/" + file_name, header=True, inferSchema=True)

# Show first 5 rows
df.show(5)

# COMMAND ----------

import pandas as pd

file_path = "/tmp/On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2008_11.csv"

pdf = pd.read_csv(file_path)

print(pdf.head())

# COMMAND ----------

# Sabhi columns ko string bana do

pdf = pdf.astype(str)

df = spark.createDataFrame(pdf)

df.show(5)

# COMMAND ----------

print("Total Rows :", df.count())
print("Total Columns :", len(df.columns))

# COMMAND ----------

df.select(df.columns[:5]).show(5)


# COMMAND ----------

# Q5 - Convert Spark DataFrame to Pandas DataFrame

pdf = df.limit(1000).toPandas()

print("Pandas DataFrame Created Successfully")

# COMMAND ----------

# Q5 - Save Pandas DataFrame as CSV

pdf.to_csv("/tmp/output.csv", index=False)

print("CSV File Created Successfully")

# COMMAND ----------

# Q5 - Upload CSV file to S3

s3.upload_file(
    "/tmp/output.csv",
    bucket_name,
    "output.csv"
)

print("DataFrame Uploaded to S3 Successfully")

# COMMAND ----------

# Q6 - Find unique months

months = pdf["Month"].unique()

print("Available Months:", months)

# COMMAND ----------

# Q6 - Store Data in S3 using Partitions

for month in months:

    # Month ke hisaab se data alag karo
    month_data = pdf[pdf["Month"] == month]

    # Temporary CSV file banao
    file_path = f"/tmp/month_{month}.csv"

    # CSV save karo
    month_data.to_csv(file_path, index=False)

    # S3 Bucket me upload karo
    s3.upload_file(
        file_path,
        bucket_name,
        f"partition/month={month}/data.csv"
    )

print("Partition Files Uploaded Successfully")