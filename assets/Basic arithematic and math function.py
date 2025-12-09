# Databricks notebook source
df=spark.read.table("population_metrics.default.countries_population")
df.display()

# COMMAND ----------

from pyspark.sql.functions import col,round,least,greatest
# pyspark.sql.functions 

# COMMAND ----------

#if we want to get a new colum we use withColumn ("columnname",expression)
df1=df.withColumn("population_forecast_2023",round((col("population")*1.2),1))
df1.display()

# COMMAND ----------

df3=df.withColumn("population_density",round((col("population")/col("area_km2")),2))
df3.display()

# COMMAND ----------

df.select(
    "NAME",
    "NATIONALITY",
    least("POPULATION","area_km2").alias("lower_of_pop_area"),
    greatest("POPULATION","area_km2").alias("greatest_of_pop_area")


).display()