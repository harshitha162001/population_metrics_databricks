# Databricks notebook source
df=spark.read.table("population_metrics.default.countries_population")
df.display()

# COMMAND ----------


df.select("country_id","name","population").display()

# COMMAND ----------

#column object
df1=df.select(df["country_id"].alias("id"),df["name"].alias("country_name"))
df1.display()
type(df["country_id"])

# COMMAND ----------

#attribute access
# not supported
df1=df.select(df.name.alias("country_name"))
df1.display()
type(df.country_id)

# COMMAND ----------

from pyspark.sql.functions import col
df.select(col("country_id").alias("id"),col("name").alias("country_name"),col("population").alias("population")).display()


# COMMAND ----------

from pyspark.sql.functions import col
from pyspark.sql.functions import upper

# COMMAND ----------

df.select(
    col("country_id").alias("id"),
    upper(col("name")).alias("upper_name"),
    (col("population")/col("area_km2")).alias("population_density")
).display()

# COMMAND ----------

df.selectExpr(
    "country_id as id",
    "upper(name) as upper_name",
    "(population/area_km2) as population_density"
).display()