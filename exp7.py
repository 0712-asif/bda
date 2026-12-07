
open("Book1.csv","w").write("ID,Name,Marks\n1,asif,85\n2,tushar,90\n3,sentamil,75\n4,shashank,80\n5,Rohith,55\n")

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CSV RDD").getOrCreate()

rdd = spark.read.format("csv").option("header", "true").load("Book1.csv").rdd

print(rdd.take(5))

df = rdd.toDF()

df.describe().show()
