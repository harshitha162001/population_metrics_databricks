# Databricks notebook source
from pyspark.sql.types import *
#in the result it will not include regionid (when you partion the data it does not include the partitioned)
#good for reading the specifield data (if regionid =10)querieng onthis data
#it does not do full scaning of the data
#it also supports parallism,each partition directory can be read in parallel ,helping large data scans
#we can partion multiple column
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

df.write.format("csv").partitionBy("REGION_ID","SUB_REGION_ID").mode("overwrite").save("/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population_partitioned")