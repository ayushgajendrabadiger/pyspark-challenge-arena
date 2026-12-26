from pyspark.sql.functions import *
from pyspark.sql.window import Window
window = Window.orderBy('ORDER_DATE').partitionBy('PRODUCT')
df = product_sales.withColumn(
    'CUMULATIVE_SALES',sum('SALES').over(window)
)
df.show()
