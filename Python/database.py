import pandas as pd
import sqlite3

# Read the cleaned dataset
df = pd.read_csv("../Data/cleaned_transaction_data.csv")

# Create (or connect to) SQLite database
conn = sqlite3.connect("../SQL/retail_sales.db")

# Save DataFrame as a table named sales
df.to_sql("sales", conn, if_exists="replace", index=False)

# Close the connection
conn.close()

print("✅ Database created successfully!")
print("Database Name : retail_sales.db")
print("Table Name    : sales")