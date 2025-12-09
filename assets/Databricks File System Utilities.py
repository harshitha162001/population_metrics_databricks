# Databricks notebook source
# MAGIC %md
# MAGIC ### 🔗 Links and Resources
# MAGIC - [Databricks File System Utilieis](https://learn.microsoft.com/en-us/azure/databricks/dev-tools/databricks-utils#dbutils-fs)

# COMMAND ----------

# Documentation for dbutils
#efs:filesystem,listing,coping,moving,previewing,deleting fils or folders

dbutils.help()


# COMMAND ----------

# Documentation for dbutils.fs

dbutils.fs.help()

# COMMAND ----------

# MAGIC %md
# MAGIC ### 📌 Copying Files and Directories

# COMMAND ----------

# Documentation for dbutils.fs.cp

help(dbutils.fs.cp)

# COMMAND ----------

# Copying a file

dbutils.fs.cp(
    "/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population/part-00000-tid-7237877979976508564-2f14af80-69c5-42c1-94d0-0b3daf1848ca-134-1-c000.csv","/Volumes/population_metrics/landingdata/datasets/output_dataset")

# COMMAND ----------

# Copying a directory
# Must specify recurse=True

dbutils.fs.cp(
    "/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population/",
    "/Volumes/population_metrics/landingdata/datasets/output_dataset/countries_population_copy/",
    recurse=True
)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 📌 Deleting Files and Directories

# COMMAND ----------

# Documentation on dbutils.fs.rm

help(dbutils.fs.rm)

# COMMAND ----------

# Remove a file

dbutils.fs.rm("/Volumes/population_metrics/landingdata/datasets/output_dataset/part-00000-tid-7237877979976508564-2f14af80-69c5-42c1-94d0-0b3daf1848ca-134-1-c000.csv")

# COMMAND ----------

# Remove a directory
# Must specify recurse=True

dbutils.fs.rm("/Volumes/population_metrics/landingdata/datasets/output_dataset/countries_population_copy/", recurse=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 📌 Listing the contents of a Directory

# COMMAND ----------

# Documentation on dbutils.fs.ls

help(dbutils.fs.ls)

# COMMAND ----------

# Displaying the contents of a directory

#display(dbutils.fs.ls("/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population/"))

display(dbutils.fs.ls("/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population/part-00000-tid-7237877979976508564-2f14af80-69c5-42c1-94d0-0b3daf1848ca-134-1-c000.csv"))


# COMMAND ----------

# MAGIC %md
# MAGIC ### 📌 Displaying the contents of a File

# COMMAND ----------

# Displaying the contents of a file
display(dbutils.fs.head("/Volumes/population_metrics/landingdata/datasets/output_dataset/csv/countries_population/part-00000-tid-7237877979976508564-2f14af80-69c5-42c1-94d0-0b3daf1848ca-134-1-c000.csv"))