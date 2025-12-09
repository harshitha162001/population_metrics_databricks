# Databricks notebook source
from pyspark.sql.types import *
#2 methods one is adding scema or format with json only

path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population/countries_population.csv"

schema=StructType([
StructField("COUNTRY_ID",IntegerType(),False),
StructField("NAME",StringType(),True),
StructField("NATIONALITY",StringType(),True),
StructField("COUNTRY_CODE",StringType(),True),
StructField("ISO_ALPHA2",StringType(),True),
StructField("CAPITAL",StringType(),True),
StructField("POPULATION",IntegerType(),True),
StructField("area_km2",IntegerType(),True),
StructField("REGION_ID",IntegerType(),True),
StructField("SUB_REGION_ID",IntegerType(),True)
])
#df=spark.read.format("csv").schema(schema).options(header=True).load(path)
df=spark.read.format("csv").schema(schema).options(header=True).load(path)
df.display()

# COMMAND ----------

dff=df.write.format("parquet").mode("overwrite").save("/Volumes/population_metrics/landingdata/datasets/output_dataset/parquet/countries_population.orc")

# COMMAND ----------

df=spark.read.parquet("/Volumes/population_metrics/landingdata/datasets/output_dataset/parquet/countries_population.orc")
df.display()