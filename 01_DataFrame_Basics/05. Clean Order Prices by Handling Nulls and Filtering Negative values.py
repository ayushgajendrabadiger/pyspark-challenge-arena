from pyspark.sql.functions import col
df_result = orders.fillna({
                       'price':0,
                       'discount':0
                        })
df_result = df_result.withColumn('NET_PRICE',col('price') - col('discount'))
df_result = df_result.filter(col('net_price') > 0).select('ORDER_ID','NET_PRICE')
df_result.show()
