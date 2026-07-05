import sqlite3
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Connect to the database
conn = sqlite3.connect("../SQL/retail_sales.db")

# Query 1: Show first 10 rows
query = """
SELECT *
FROM sales
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print(result)

conn.close()