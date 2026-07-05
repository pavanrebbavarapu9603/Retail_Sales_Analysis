import sqlite3
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

conn = sqlite3.connect("../SQL/retail_sales.db")

queries = {
    "Total Transactions":
    """
    SELECT COUNT(*) AS Total_Transactions
    FROM sales;
    """,

    "Total Revenue":
    """
    SELECT ROUND(SUM(Revenue),2) AS Total_Revenue
    FROM sales;
    """,

    "Average Revenue Per Transaction":
    """
    SELECT ROUND(AVG(Revenue),2) AS Avg_Revenue
    FROM sales;
    """,

    "Top 10 Selling Products":
    """
    SELECT ItemDescription,
           SUM(NumberOfItemsPurchased) AS Total_Items_Sold
    FROM sales
    GROUP BY ItemDescription
    ORDER BY Total_Items_Sold DESC
    LIMIT 10;
    """,

    "Top 10 Revenue Products":
    """
    SELECT ItemDescription,
           ROUND(SUM(Revenue),2) AS Revenue
    FROM sales
    GROUP BY ItemDescription
    ORDER BY Revenue DESC
    LIMIT 10;
    """,

    "Top 10 Countries":
    """
    SELECT Country,
           ROUND(SUM(Revenue),2) AS Revenue
    FROM sales
    GROUP BY Country
    ORDER BY Revenue DESC
    LIMIT 10;
    """
}

for title, query in queries.items():

    print("\n" + "="*70)
    print(title)
    print("="*70)

    df = pd.read_sql_query(query, conn)

    print(df)

conn.close()