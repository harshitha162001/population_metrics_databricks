# Databricks notebook source
# MAGIC %md
# MAGIC https://docs.delta.io/latest/delta-update.html

# COMMAND ----------

spark.read.table("population_metrics.default.country_regions").display()

# COMMAND ----------

from delta.tables import *
from pyspark.sql.functions import *

# COMMAND ----------

dt=DeltaTable.forName(spark,"population_metrics.default.country_regions")


# COMMAND ----------

dt.update(
    condition = "name='Asia'",
    set={
        "id":lit(1000),
        "name":upper("name")
    }
)

# COMMAND ----------



# COMMAND ----------

dt.update(
    condition=col("name")=='ASIA',
    set={
        "id":lit(100),
        "name":upper("name")
    }
)

# COMMAND ----------

dt.update(
    condition=None,
    set={
        "name":upper("name")
    }
 
)

# COMMAND ----------

dt.delete("id=100")