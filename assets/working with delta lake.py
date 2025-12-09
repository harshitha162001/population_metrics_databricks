# Databricks notebook source
#Delta lake builds on the parquet file format and adds additional features such as Acid transactions,scalable metadata handling and schema enforcing.
#Delta logs at high level
#Delta log is your tables journal of changes so each json and CRC pair is the discrete commit
from pyspark.sql.types import *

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
df=spark.read.format("csv").schema(schema).load(path)
df.display()

# COMMAND ----------

df.write.format("delta").mode("overwrite").save("/Volumes/population_metrics/landingdata/datasets/output_dataset/deltalake/countries_population")

# COMMAND ----------

df=spark.read.format("delta").load("/Volumes/population_metrics/landingdata/datasets/output_dataset/deltalake/countries_population")
df.display()