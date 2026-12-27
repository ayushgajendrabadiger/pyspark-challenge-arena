from pyspark.sql.functions import *

df_result = cinema.filter((col('ID') % 2 == 1) & ((lower(col('DESCRIPTION')) != 'boring') | col('DESCRIPTION').isNull()))
df_result = df_result.orderBy(col("rating").desc(), col("id").asc())
df_result.show()
