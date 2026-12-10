from pyspark.sql.functions import avg, col, lag
from pyspark.sql.window import Window

monthly = monthly_orders  
monthly = monthly_orders.groupBy('ORDER_MONTH').agg(
    avg('AMOUNT').alias('avg_order_value')
)

window_spec = Window.orderBy('ORDER_MONTH')
df_result = monthly.withColumn(
    'PREV_AOV',
    lag('avg_order_value', 1).over(window_spec)
)

df_result = df_result.withColumn(
    'aov_change',
    col('avg_order_value') - col('PREV_AOV')
)

df_result.show()
