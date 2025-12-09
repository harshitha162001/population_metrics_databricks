# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

df.sort("population").display()

# COMMAND ----------

df.sort("population", ascending=False).display()

# COMMAND ----------

df.sort("region","population",ascending=False).limit(5).display()

# COMMAND ----------

df.sort(df.region.asc(),df.population.desc()).limit(15).display()

# COMMAND ----------

