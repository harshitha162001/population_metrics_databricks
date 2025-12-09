# Databricks notebook source
# MAGIC
# MAGIC
# MAGIC %sql
# MAGIC CREATE VIEW population_metrics.default.top_2population AS
# MAGIC SELECT * FROM population_metrics.default.countries_population ORDER BY population DESC LIMIT 2;

# COMMAND ----------

# MAGIC %md
# MAGIC #A view is like a virtual table.
# MAGIC #It doesn’t store data itself — instead, it shows data that comes from a query on one or more real tables.
# MAGIC
# MAGIC # CREATE VIEW <view_name> AS
# MAGIC # SELECT <Query>;****

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from population_metrics.default.top_2population