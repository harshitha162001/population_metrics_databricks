# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

from pyspark.sql.functions import expr,when

# COMMAND ----------

sql_string="""
case 
when population >300000000 then 'High'
when population>30000000 then 'Medium'
else 'Small'
end
"""

# COMMAND ----------

df.withColumn("Population_class",expr(sql_string)).display()

# COMMAND ----------

df.select("country",
          "region",
          "sub_region",
          "population",
          "area_km2",
          expr(sql_string).alias("Population_class")
          ).display()

# COMMAND ----------

df = df.select(
    "country",
    "region",
    "sub_region",
    "population",
    "area_km2",
    when(
        df["population"] > 300000000, "High"
    ).when(
        df["population"] > 30000000, "Medium"
    ).otherwise(
        "Small"
    ).alias("Population_class")
)
display(df)

# COMMAND ----------

df.withColumn("Population_class",
              when(df["population"] > 300000000,"High").\
    when(df["population"] > 3000000,"Medium").\
        otherwise("Small")).\
            display()