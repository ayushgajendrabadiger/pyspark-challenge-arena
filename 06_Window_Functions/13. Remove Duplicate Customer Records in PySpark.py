from pyspark.sql.window import Window 
from pyspark.sql.functions import *

w = Window.partitionBy("customer_name", "email", "phone").orderBy('CUSTOMER_ID')  

df_result = customers.withColumn('rn',row_number().over(w))
df_result = df_result.filter(col('rn')==1) 
df_result = df_result.select(
    col('customer_id'),
    col('customer_name'),
    col('email'),
    col('phone')
)
df_result.show()
