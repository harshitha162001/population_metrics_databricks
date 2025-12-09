# Databricks notebook source
# MAGIC %md
# MAGIC (targetDF
# MAGIC   .merge(sourceDF, "source.key = target.key")
# MAGIC   .whenMatchedUpdateAll()
# MAGIC   .whenNotMatchedInsertAll()
# MAGIC   .whenNotMatchedBySourceDelete()
# MAGIC   .execute()
# MAGIC )

# COMMAND ----------

from delta.tables import *

# COMMAND ----------

dt=DeltaTable.forName(spark,"population_metrics.default.country_regions")

# COMMAND ----------

dt.toDF().display()

# COMMAND ----------

df=spark.read.format("csv").options(Header=True).schema("id int ,name string").load("/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/country_regions/")

# COMMAND ----------

df.display()

# COMMAND ----------

dt.alias("target").merge(df.alias("source"), "target.id=source.id").whenMatchedUpdateAll() .whenNotMatchedInsertAll() .whenNotMatchedBySourceDelete() .execute() 

# COMMAND ----------

dt.alias("target").merge(df.alias("source"), "target.id=source.id").whenMatchedUpdate(set={"target.name":"source.name"}) .whenNotMatchedInsert(values={"id":"source.id","name":"source.name"})  .execute()

# COMMAND ----------

