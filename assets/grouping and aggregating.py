# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

from pyspark.sql.functions import sum,avg

# COMMAND ----------

df.groupBy("region").sum("population").display()

# COMMAND ----------

df.groupBy("region","sub_region").agg(
    sum("population").alias("total_population"),avg("population").alias("avg_population")
).display()


# COMMAND ----------

