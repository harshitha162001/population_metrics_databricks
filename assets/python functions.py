# Databricks notebook source
#so here we are using pyspark functiom
from pyspark.sql.functions import current_timestamp

def add_processed_timestamp(df):
    return df.withColumn("processed_timestamp", current_timestamp())

# COMMAND ----------

df=spark.read.table("population_metrics.default.country_consolidated")

# COMMAND ----------

add_processed_timestamp(df).display()

# COMMAND ----------

from pyspark.sql.functions import round

def divide_cols(col1,col2):
    return round(col1/col2,2)

# COMMAND ----------

dff=df.withColumn("population_density",divide_cols(df.population,df.area_km2)).display()

# COMMAND ----------

from pyspark.sql.functions import col, round

dff = df.withColumn(
    "population_density",
    round(
        col("population").cast("double") / col("area_km2").cast("double"),
        2
    )
)

display(
    dff.select(
        "country",
        "region",
        "sub_region",
        "population_density"
    )
)

# COMMAND ----------


def divide_cols(col1,col2):
    return df.withColumn("population_density", round(col1/col2,2))

# COMMAND ----------

df=spark.read.table("population_metrics.default.country_consolidated")

# COMMAND ----------

divide_cols(df.population,df.area_km2).display()