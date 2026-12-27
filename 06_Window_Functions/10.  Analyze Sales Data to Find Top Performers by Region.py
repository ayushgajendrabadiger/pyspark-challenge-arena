from pyspark.sql.functions import sum, row_number
from pyspark.sql.window import Window

window = Window.partitionBy('REGION').orderBy(col('SALES_AMOUNT').desc())
df = (
       sales_data.withColumn('TOTAL_SALES',row_number().over(window))
       .filter(col('TOTAL_SALES')<=2)
       .select(
        col('REGION'),
        col('SALESPERSON'),
        col('SALES_AMOUNT').alias('TOTAL_SALES')
       )
)
df.show()
