import sqlite3
import pandas as pd

conn = sqlite3.connect("practice.db")

query = """
SELECT sales_orders.so_number, sales_orders.lpo_number
FROM sales_orders
WHERE lpo_number IS NULL
"""

df = pd.read_sql_query(query, conn)
df.to_csv("q4_orders_without_lpo.csv", index=False)
print(df)
conn.close()