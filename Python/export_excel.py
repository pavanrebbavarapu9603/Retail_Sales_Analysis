import pandas as pd

# Read the cleaned dataset
df = pd.read_csv("../Data/cleaned_transaction_data.csv")

# Export to Excel
df.to_excel("../Excel/retail_sales_analysis.xlsx", index=False)

print("✅ Excel file created successfully!")