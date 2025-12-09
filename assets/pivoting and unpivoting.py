# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

df.groupBy("region").pivot("region").sum("population").display()

# COMMAND ----------

df_pivot=df.groupBy("sub_region").pivot("region", ["Asia", "Europe","America"]).sum("population").display()

# COMMAND ----------

df_pivot.unpivot(
    ids="sub_region",
    values=["Asia", "Europe", "America"],
    variableColumnName="region",
    valueColumnName="population"
).display()