# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE TABLE population_metrics.default.countries_population_2(
# MAGIC   country_id integer,
# MAGIC   name string,
# MAGIC   nationality string,
# MAGIC   country_code string,
# MAGIC   iso_alpha2 string,
# MAGIC   capital string,
# MAGIC   area_km2 integer,
# MAGIC   population integer,
# MAGIC   region_id integer,
# MAGIC   sub_region_id integer
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from population_metrics.default.countries_population_2

# COMMAND ----------

df=spark.read.table("population_metrics.default.countries_population")
df.display()

# COMMAND ----------

df.write.mode("append").saveAsTable("population_metrics.default.countries_population_2")
df.display()

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE population_metrics.default.countries_population_3
# MAGIC AS
# MAGIC SELECT * FROM population_metrics.default.countries_population_2
# MAGIC
# MAGIC     
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM population_metrics.default.countries_population_3