import sqlite3
import pandas as pd

conn = sqlite3.connect("practice.db")

query = """
SELECT sales_orders.so_number,
sales_orders.lpo_number, 
sales_orders.total_amount AS so_total_amount, 
lpo.total_amount AS lpo_total_amount,
sales_orders.total_amount - lpo.total_amount AS amount_difference

FROM sales_orders
JOIN lpo ON sales_orders.lpo_number = lpo.lpo_number 
WHERE sales_orders.total_amount != lpo.total_amount
"""

df = pd.read_sql_query(query, conn)
df.to_csv("q3_amount_mismatch.csv", index=False)
print(df)
conn.close()