from pyspark.sql.functions import *
df_result = employees 
df_result.withColumn('BONUS',df_result['SALARY'] * 0.1).show()
