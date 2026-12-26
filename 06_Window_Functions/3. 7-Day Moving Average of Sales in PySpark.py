from pyspark.sql.functions import *
from pyspark.sql.window import Window

window = Window.orderBy("ORDER_DATE").rowsBetween(-6, 0)

df = daily_traffic.withColumn(
    "MOVING_AVG_7DAY",
    round(avg("SALES").over(window), 2)
)

df.show()
