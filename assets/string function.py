# Databricks notebook source
from pyspark.sql.functions import length,char_length,upper,lower,lit,concat,concat_ws

# COMMAND ----------

df=spark.read.table("population_metrics.default.countries_population")
df.display()

# COMMAND ----------

df.select(
    "NAME",
    length("NAME").alias("NAME_LENGTH"),
    upper("NAME").alias("NAME_UPPER"),
    lower("NAME").alias("NAME_LOWER"),
    char_length("NAME").alias("NAME_CHAR_LENGTH")
).display()

# COMMAND ----------

# MAGIC %md
# MAGIC lit() is used to create a column with a literal (constant) value in a DataFrame.
# MAGIC It comes from the pyspark.sql.functions module.
# MAGIC to entire row it create a constant value

# COMMAND ----------

df.select(
  "NAME",
  lit("HELLO")
).display()

# COMMAND ----------

# how much also we can concat 
df.select(
    "name",
    "capital",
    concat("name",lit(", "),"capital").alias("CONCAT"),
    concat_ws(",", "name", "capital","name").alias("CONCAT_WS")
).display()