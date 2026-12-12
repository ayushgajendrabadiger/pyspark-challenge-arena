from pyspark.sql.functions import col
df_result = employees  
df_result.filter(df_result['SALARY'] > 55000).show()
