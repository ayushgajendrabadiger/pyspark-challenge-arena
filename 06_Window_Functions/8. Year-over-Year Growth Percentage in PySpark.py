from pyspark.sql.functions import *
from pyspark.sql.window import Window

w = Window.orderBy("sales_year")
df = yearly_sales.withColumn('PREV_YEAR_SALES',F.lag("sales").over(w))
dfff = df.withColumn('YOY_GROWTH_PCT', round((df['SALES'] - df['PREV_YEAR_SALES']) / df['PREV_YEAR_SALES'] * 100,2))
dfff.show()
