# Databricks notebook source
from pyspark.sql.functions import col,to_date,to_timestamp,date_format

# COMMAND ----------



schema="name string, hire_date string"
data=[
    ("John", "15-06-2026"),
    ("Jane", "25-09-2023"),
    ("Bob", "12-03-2024")
]
df=spark.createDataFrame(data, schema)
df.display()

# COMMAND ----------

df=df.withColumn("hire_date",to_date(col("hire_date"),"dd-MM-yyyy"))
df.display()

# COMMAND ----------

df.withColumn("hire_date_converted", to_date(col("hire_date"), "dd-MM-yyyy")).display()

# COMMAND ----------

df1=df.withColumn("hire_date_convderted", to_timestamp(col("hire_date"), "dd-MM-yyyy"))
df1.display()

# COMMAND ----------

df1.withColumn("month, year",date_format("hire_date_convderted", "MM ,yyyy")).display()

# COMMAND ----------

