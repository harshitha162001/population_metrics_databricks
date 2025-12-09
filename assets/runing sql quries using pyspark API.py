# Databricks notebook source
# MAGIC %sql
# MAGIC select * from population_metrics.default.countries_population

# COMMAND ----------

# MAGIC %md
# MAGIC why we use sql ,
# MAGIC its because there are certian operations in spark when it comes to unity catalog that can only be performed via sql syntax
# MAGIC **this will include creating catalog,schemas with code ,dropping unity catalog object**

# COMMAND ----------


sql_string="select * from population_metrics.default.countries_population"
spark.sql(sql_string).display()