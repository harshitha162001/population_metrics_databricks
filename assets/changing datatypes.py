# Databricks notebook source
df=spark.read.table("population_metrics.default.countries_population")
df.dtypes

# COMMAND ----------

#int to string is possible but string to in is not posible

from pyspark.sql.functions import col
from pyspark.sql.types import StringType
df1 = df.select(col("NAME").cast(StringType()).alias("country_name"), col("country_id").cast(StringType()).alias("id"))
df1.dtypes

# COMMAND ----------

df3=df.withColumns({
    "country_id":col("country_id").cast(StringType()),
    "population":col("population").cast(StringType()),
    "area_km2":col("area_km2").cast(StringType()),
    "region_id":col("region_id").cast(StringType()),
    "sub_region_id":col("sub_region_id").cast(StringType())
    
})
df3.dtypes