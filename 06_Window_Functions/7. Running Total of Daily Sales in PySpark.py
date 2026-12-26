from pyspark.sql.window import Window
from pyspark.sql.functions import *

w = Window.orderBy('ORDER_DATE')
df = daily_sales.withColumn('Running_Total',sum('SALES').over(w))
df.show()
