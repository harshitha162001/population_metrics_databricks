# Databricks notebook source
#Optimized Raw Columnar
#its a free open source ,colum oriented data storage format thats designed for high level performance,large scale data proccessing
#it does not need any scema it internally stores schema information by itself
path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population"
df=spark.read.format("csv").load(path)
df.display()





# COMMAND ----------

dff=df.write.format("orc").mode("overwrite").save("/Volumes/population_metrics/landingdata/datasets/output_dataset/orc/countries_population.orc")
