from pyspark.sql.functions import *

df_result = cinema.filter((col('ID') % 2 == 1) & (col('DESCRIPTION') != 'boring') | (col('DESCRIPTION').isNull()))
df_result = df_result.orderBy('RATING',ascending=False)
df_result.show()
