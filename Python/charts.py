import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to database
conn = sqlite3.connect("../SQL/retail_sales.db")

# ----------------------------------------------------
# Chart 1 : Top 10 Selling Products
# ----------------------------------------------------

query = """
SELECT ItemDescription,
SUM(NumberOfItemsPurchased) AS Total_Items_Sold
FROM sales
GROUP BY ItemDescription
ORDER BY Total_Items_Sold DESC
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)

plt.figure(figsize=(12,6))
plt.bar(df["ItemDescription"], df["Total_Items_Sold"])
plt.xticks(rotation=90)
plt.title("Top 10 Selling Products")
plt.xlabel("Products")
plt.ylabel("Items Sold")
plt.tight_layout()
plt.savefig("../Charts/top10_products.png")
plt.close()

print("✅ top10_products.png created")

# ----------------------------------------------------
# Chart 2 : Revenue by Country
# ----------------------------------------------------

query = """
SELECT Country,
SUM(Revenue) AS Revenue
FROM sales
GROUP BY Country
ORDER BY Revenue DESC
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)

plt.figure(figsize=(8,8))
plt.pie(
    df["Revenue"],
    labels=df["Country"],
    autopct="%1.1f%%"
)
plt.title("Revenue by Country")
plt.tight_layout()
plt.savefig("../Charts/revenue_by_country.png")
plt.close()

print("✅ revenue_by_country.png created")

# ----------------------------------------------------
# Chart 3 : Monthly Revenue
# ----------------------------------------------------

query = """
SELECT
strftime('%Y-%m', TransactionTime) AS Month,
SUM(Revenue) AS Revenue
FROM sales
GROUP BY Month
ORDER BY Month;
"""

df = pd.read_sql_query(query, conn)

plt.figure(figsize=(12,6))
plt.plot(df["Month"], df["Revenue"], marker="o")
plt.xticks(rotation=90)
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("../Charts/monthly_revenue.png")
plt.close()

print("✅ monthly_revenue.png created")

# ----------------------------------------------------
# Chart 4 : Revenue Distribution
# ----------------------------------------------------

query = """
SELECT Revenue
FROM sales;
"""

df = pd.read_sql_query(query, conn)

plt.figure(figsize=(10,6))
plt.hist(df["Revenue"], bins=30)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("../Charts/revenue_distribution.png")
plt.close()

print("✅ revenue_distribution.png created")

conn.close()

print("\n🎉 ALL CHARTS CREATED SUCCESSFULLY!")