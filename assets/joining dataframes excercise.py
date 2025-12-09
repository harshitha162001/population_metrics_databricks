# Databricks notebook source
df=spark.read.table("population_metrics.default.countries_population")
df1=spark.read.table("population_metrics.default.country_regions")
df2=spark.read.table("population_metrics.default.country_sub_regions1")
df1.display()
df.display()
df2.display()

# COMMAND ----------

from pyspark.sql.functions import col

# COMMAND ----------

df_countries=spark.read.table("population_metrics.default.countries_population").\
    select("country_id",col("name").alias("country"),"population","area_km2","region_id","sub_region_id")
  

df_countries.display()


# COMMAND ----------

df_regions=spark.read.table("population_metrics.default.country_regions").select("id",col("name").alias("region"))
df_regions.display()


# COMMAND ----------

df_subregion=spark.read.table("population_metrics.default.country_sub_regions1").select("id",col("name").alias("sub_region"))
df_subregion.display()

# COMMAND ----------

df1_int=df_countries.join(df_regions,df_countries.region_id==df_regions.id,"left").\
    select("country_id","country","region","population","area_km2","sub_region_id")
df1_int.display()

# COMMAND ----------

df_final = df1_int.join(
    df_subregion,
    df1_int.sub_region_id == df_subregion.id,
    "left"
).select(
    "country_id",
    "country",
    "region",
    "sub_region",
    "population",
    "area_km2"
)

display(df_final)

# COMMAND ----------

df_final.write.option("mergeSchema","true").mode("overwrite").saveAsTable("population_metrics.default.country_consolidated")
df_final.display()

# COMMAND ----------

# This alternate syntax uses a single fluent method‐chain on the DataFrames (rather than intermediate variables) to perform both joins, selections, and the write in one continuous pipeline

df_countries.\
            join(df_regions,df_countries.region_id == df_regions.id, "left").\
            select("country_id", "country", "region_id", "population", "area_km2", "sub_region_id").\
            join(df_subregion, df_countries.sub_region_id.id == df_subregion.id, "left").\
            select("country_id","country", "region_id", "sub_region_id", "population", "area_km2").\
            write.mode("overwrite").saveAsTable("population_metrics.default.countries_consolidated")