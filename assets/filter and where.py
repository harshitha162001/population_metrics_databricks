# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

df.where(df.region =='Asia').display()


# COMMAND ----------

df.filter(df.region =='Asia').display()

# COMMAND ----------

df.filter("region='Asia'").display()

# COMMAND ----------

df.filter((df.region =='Asia') | (df.region =='Europe')).display()


# COMMAND ----------

df.filter("region ='Asia' or region ='Europe'").display()


# COMMAND ----------

df.filter(
    (df["region"] == "Europe") & (df["country"] == "Sweden")
).display()

# COMMAND ----------

df.filter("region='Europe' and country='India'").display()

# COMMAND ----------

df.where((df.population/df.area_km2) > 1000).display()


# COMMAND ----------

df.where("(population/area_km2) > 1000").display()