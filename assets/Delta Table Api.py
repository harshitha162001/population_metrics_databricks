# Databricks notebook source
#to write the data back to delta table(delta lake table)(we will use data frame writer api ,which has only append and overwrite) we have only two option append and overwrite(it essentially deletes the records and recreates them) but we cant update individual records ,deleting individual records,combining updates,deletes ,inserts with merge operation thats where the Delta table api comes
#The delta table api lets you to interact directly with delta table ,it provides with update ,delete ,merging

# COMMAND ----------

A — Atomicity

“All or nothing.”
A transaction either completes fully or does not happen at all.

C — Consistency

The database must stay correct and follow all rules.
After a transaction, the data should still be valid.

I — Isolation

Transactions do not interfere with each other.
Each one behaves as if it is running alone.

D — Durability

Once a transaction is committed, the data is saved permanently, even if the system crashes

# COMMAND ----------

#deltaTable=DetalTable.forName(spark."tblname")

# COMMAND ----------

from delta.tables import DeltaTable

# COMMAND ----------

dt=DeltaTable.forName(spark,"population_metrics.default.country_regions")

# COMMAND ----------

dt2=DeltaTable.forPath(spark,"/Volumes/population_metrics/landingdata/datasets/output_dataset/deltalake/countries_population/")

# COMMAND ----------

type(dt2)