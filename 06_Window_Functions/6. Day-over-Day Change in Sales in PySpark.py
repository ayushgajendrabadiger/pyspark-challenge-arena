from pyspark.sql.functions import *
from pyspark.sql.window import Window

w = Window.orderBy("order_date")
df = daily_sales.withColumn('PREV_DAY_SALES',F.lag('SALES').over(w))
dff = df.withColumn('DOD_CHANGE',df['sales'] - df['prev_day_sales'])
dff.show()
