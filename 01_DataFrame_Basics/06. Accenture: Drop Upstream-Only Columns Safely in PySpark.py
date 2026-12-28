from pyspark.sql.functions import *
df_result = employees.select('EMPLOYEE_ID','EMPLOYEE_NAME','DEPARTMENT','CITY','SALARY')
df_result.show()
