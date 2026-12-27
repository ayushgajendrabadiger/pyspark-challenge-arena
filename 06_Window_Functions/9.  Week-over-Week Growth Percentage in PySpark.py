from pyspark.sql.functions import *
from pyspark.sql.window import Window

w = Window.orderBy("week_start")
df = weekly_sales.withColumn('PREV_WEEK_SALES',F.lag('SALES').over(w))
dff = df.withColumn('WOW_GROWTH_PCT',round((df['SALES'] - df['PREV_WEEK_SALES']) / df['PREV_WEEK_SALES'] * 100 , 2 ))
dff.show()
