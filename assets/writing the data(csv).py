# Databricks notebook source
path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population/countries_population.csv"
df=spark.read.format("csv").options(header=True).load(path)
df.display()

# COMMAND ----------

output_path="/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population"

# COMMAND ----------

df.write.format("csv").save(output_path)

# COMMAND ----------

df.write.csv(output_path)

# COMMAND ----------

# MAGIC %md
# MAGIC part-00000-tid-4845688379776913382-e7630dd7-3f2d-40dd-b8a8-e5d8264e4df0-128-1-c000
# MAGIC the new data has this \n
# MAGIC **part-00000 partitioned file**
# MAGIC **-tid-4845688379776913382 --task attempt id**,using this identifier you can trace which executor and attempts wrote this data file
# MAGIC **e7630dd7-3f2d-40dd-b8a8-e5d8264e4df0-128-1-c000  --uid -->job or stage identifier** this guarentees uniqueness accros jobs and prevents name clashes
# MAGIC
# MAGIC append: Append contents of this DataFrame to existing data.(appending rows to a table instad of overwting it)
# MAGIC
# MAGIC overwrite: Overwrite existing data.
# MAGIC
# MAGIC ignore: Silently ignore this operation if data already exists.
# MAGIC
# MAGIC error or errorifexists (default case): Throw an exception if data already exists.

# COMMAND ----------

df.write.mode("append").format("csv").options(header=True).save(output_path)

# COMMAND ----------

df.write.mode("overwrite").format("csv").options(header=True,sep="|").save(output_path)