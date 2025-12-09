# Databricks notebook source
from pyspark.sql.types import *
#display is the databricks specific helper that renders the dataframe as a interactive HTML table
#we can sort the data 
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

df.show(n=200)

# COMMAND ----------

display(df)