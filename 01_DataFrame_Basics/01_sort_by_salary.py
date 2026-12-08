from pyspark.sql.functions import *
df_result = employees  
df_result.orderBy('SALARY',ascending=False).show()
