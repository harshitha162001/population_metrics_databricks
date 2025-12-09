# Databricks notebook source
from pyspark.sql import SparkSession
#we dont have to write this piece of codes as databricks automatically does for us
spark = SparkSession.builder.getOrCreate()

# COMMAND ----------

path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population/countries_population.csv"

# COMMAND ----------

df1=spark.read.csv(path,header=True,sep=',')
df1.display()

# COMMAND ----------

#spark.read.options(header=True,sep=',').format("csv").load(path).display()
#path="/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population/ this can also be loaded
df=spark.read.options(header=True,sep=',').format("csv").load(path)
df.display()

# COMMAND ----------

df=spark.read.format("csv").load("/Volumes/population_metrics/landingdata/datasets/countries_dataset/countries_dataset/csv_data/countries_population_partitioned/")
#it will ready all the files in the directory with the format csv
df.display()


# COMMAND ----------

df1.dtypes

# COMMAND ----------

# MAGIC %md
# MAGIC u can use 
# MAGIC `df.describe()
# MAGIC df.printSchema()`
# MAGIC but it will store as string in csv 
# MAGIC if we need to store age (all ing fields) as integer then use **inferSchema**
# MAGIC But infraSchema might not always assign the datatypes that are most suitable
# MAGIC it is always adviced you to specify the desired schema on read
# MAGIC To do that you can use the schema method and provi**de an SQL DDL string**
# MAGIC DDL data definition language
# MAGIC
# MAGIC

# COMMAND ----------

df2=spark.read.format("csv").options(header=True,inferSchema=True).load(path)
df2.display()

# COMMAND ----------

df2.dtypes

# COMMAND ----------

schema1="""
COUNTRY_ID integer,
NAME string,
NATIONALITY string,
COUNTRY_CODE string,
ISO_ALPHA2 string,
CAPITAL string,
POPULATION integer,
area_km2 integer,
REGION_ID integer,
SUB_REGION_ID integer
"""

# COMMAND ----------

from pyspark.sql.types import *
schema=StructType([
StructField("COUNTRY_ID",IntegerType(),False),
StructField("NAME",StringType(),True),
StructField("NATIONALITY",StringType(),True),
StructField("COUNTRY_CODE",StringType(),True),
StructField("ISO_ALPHA2",StringType(),True),
StructField("CAPITAL",StringType(),True),
StructField("POPULATION",IntegerType(),True),
StructField("area_km2",IntegerType(),True),
StructField("REGION_ID",IntegerType(),True),
StructField("SUB_REGION_ID",IntegerType(),True)
])


# COMMAND ----------

# MAGIC %md
# MAGIC -->providing schema programatically struct
# MAGIC why we want to use this instead of sql string is when you build a schema with this python api ,you are creating Python objects ,so you can import these classes so python knows what you mean.
# MAGIC By contrast ,when you use the DDL style SQL schema string you arr handling raw sql text that spark sql built in parser already understands,sparks looks the name itself
# MAGIC -->**why we want to use this approch instead of DDL ,with this programatic route you use real python objects to build your schema,so youreditor can  autocomplete ,catch typos ,let you add or change fields in code**

# COMMAND ----------

df=spark.read.format("csv").schema(schema).options(header=True).load(path)
df.display()
