# Databricks notebook source
#by using @udf we can use python function


# COMMAND ----------

from pyspark.sql.types import IntegerType
@udf(IntegerType())
def get_length(x):
    return len(x)

# COMMAND ----------

df=spark.read.table("population_metrics.default.country_consolidated")

# COMMAND ----------

df.withColumn("country_length",get_length(df.country)).display()

# COMMAND ----------

