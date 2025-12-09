# Databricks notebook source
from pyspark.sql.types import *
path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/country_regions/country_regions.csv"

schema=StructType(
    [
  StructField("id", IntegerType(), False),
  StructField("name", StringType(), True)
]
)
df=spark.read.format("csv").options(header=True).schema(schema).load(path)
df.write.mode("overwrite").options(header="true").saveAsTable("population_metrics.default.country_regions")
df.display()



# COMMAND ----------

from pyspark.sql.types import *
path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/country_sub_regions/country_sub_regions.csv"
schema=StructType(
    [
  StructField("id", IntegerType(), False),
  StructField("name", StringType(), True)
]
)
df1=spark.read.format("csv").options(header=True).schema(schema).load(path)
df1.display()




# COMMAND ----------

df1.write.option("mergeSchema", "true").options(header=True).mode("overwrite").saveAsTable(
    "population_metrics.default.country_sub_regions1"
)
df1.display()
