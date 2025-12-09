# Databricks notebook source
df=spark.read.table("population_metrics.default.country_consolidated")
df.display()

# COMMAND ----------

df.where(df.country=='Asia').display()
