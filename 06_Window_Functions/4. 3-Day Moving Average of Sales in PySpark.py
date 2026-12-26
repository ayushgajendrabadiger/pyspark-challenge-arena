from pyspark.sql.functions import *
from pyspark.sql.window import Window

w = Window.orderBy("order_date").rowsBetween(-2,0)  
df = daily_sales.withColumn('MOVING_AVG_3DAY',round(avg('SALES').over(w),2))
df.show()
