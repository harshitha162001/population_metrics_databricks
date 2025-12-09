# Databricks notebook source
from pyspark.sql.functions import col,to_date,to_timestamp,date_format,curdate,current_timestamp,timestamp_diff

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

df1=df.withColumn("last_updated_date",curdate()).withColumn("last_updated_timestamp",current_timestamp())
df.display()


# COMMAND ----------

df2=df.withColumn("days_sice_hired",timestamp_diff("MONTH","hire_date","last_updated_date"))
df2.display()

# COMMAND ----------

df2 = df.withColumn(
    "days_since_hired",
    timestamp_diff(
        "MINUTE",
        "hire_date",
        "last_updated_timestamp"
    )
)
display(df2)