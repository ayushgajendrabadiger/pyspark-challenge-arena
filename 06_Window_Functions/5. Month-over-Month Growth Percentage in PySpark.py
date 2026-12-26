from pyspark.sql.functions import *
from pyspark.sql.window import Window

w = Window.orderBy("month")
df = monthly_sales.withColumn('PREV_MONTH_SALES',F.lag("sales").over(w))
dff = df.withColumn('MOM_GROWTH_PCT',round((df['SALES']-df['PREV_MONTH_SALES']) / df['PREV_MONTH_SALES'] * 100 , 2))
dff.show()
