# Databricks notebook source
df=spark.read.table("population_metrics.default.country_regions")

# COMMAND ----------

df.display()

# COMMAND ----------

from delta.tables import *
from pyspark.sql.functions import *


# COMMAND ----------

dt=DeltaTable.forName(spark, "population_metrics.default.country_regions")
dt.delete("name='America'")# it easy tp delete sinle record

# COMMAND ----------

df=df.filter("name !='EUROPE'")
df.display()

# COMMAND ----------

df.write.mode("overwrite").saveAsTable("population_metrics.default.country_regions")#we are overwriting entire table