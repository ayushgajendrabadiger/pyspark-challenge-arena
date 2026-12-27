from pyspark.sql.functions import *
from pyspark.sql.window import Window
w = Window.partitionBy()
df = daily_traffic.withColumn('SHARE_PCT',round(col('SALES') / sum('SALES').over(w) * 100 , 2))
dff = df.orderBy(col("sales").desc()).limit(1)
dff.show()
