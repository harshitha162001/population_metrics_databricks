# Databricks notebook source
# MAGIC %md
# MAGIC tempory view are visible only to the session that created them and there are dropped when the session end
# MAGIC any session on the same workspace casn create a global temorary views
# MAGIC to use global temporary view **createOrReplaceGlobalTempView** used

# COMMAND ----------

df=spark.read.table("population_metrics.default.countries_population")
df.display()

# COMMAND ----------

df.createOrReplaceTempView("countries")


# COMMAND ----------

# MAGIC %sql
# MAGIC select * from countries

# COMMAND ----------

