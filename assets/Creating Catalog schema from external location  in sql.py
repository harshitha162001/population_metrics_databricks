# Databricks notebook source
#here im creating catalog and storing in s3

%sql
CREATE CATALOG Testcatalog
MANAGED LOCATION 's3://databricks-bucket-demo-123/'



# COMMAND ----------

# MAGIC %md
# MAGIC # CREATE {DATABASE|SCHEMA}[IF NOT EXISTS]<catalog-name>.<schema-name>
# MAGIC # [MANAGED LOCATION '<location-path>' |LOCATION '<location-path>']
# MAGIC # [WITH DBPROPERTIES (property_name=property_value [, ...])]

# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC CREATE SCHEMA testcatalog.testschema
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC CREATE VOLUME <catalog>.<schema>.<vome-name>
# MAGIC LOCATION '<Location-path>'

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME testcatalog.testschema.testvolume

# COMMAND ----------

# MAGIC %md
# MAGIC DROP CATALOG [IF_EXISTS] catalog_name [RESTRICT | CASCADE]
# MAGIC DROP SCHEMA [IF EXISTS] schema_name [RESTRICT |CASCADE]
# MAGIC DROP VOLUME [IF EXISTS] volume_name
# MAGIC DROP TABLE [IF EXISTS]  table_name

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP SCHEMA testcatalog.testschema cascade

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP CATALOG testcatalog CASCADE

# COMMAND ----------

# MAGIC %md
# MAGIC