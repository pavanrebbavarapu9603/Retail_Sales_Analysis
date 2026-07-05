
import pandas as pd

# Read dataset
df = pd.read_csv("../Data/transaction_data.csv")

print("Shape before cleaning:", df.shape)

# Check duplicates
duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

# Remove duplicates
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Fill missing ItemDescription values
df["ItemDescription"] = df["ItemDescription"].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Convert TransactionTime to datetime
df["TransactionTime"] = df["TransactionTime"].str.replace(" IST", "", regex=False)

df["TransactionTime"] = pd.to_datetime(
    df["TransactionTime"],
    format="%a %b %d %H:%M:%S %Y"
)
print("\nTransactionTime Data Type:")
print(df["TransactionTime"].dtype)
# Create Revenue column
df["Revenue"] = df["NumberOfItemsPurchased"] * df["CostPerItem"]
# Create Year and Month columns
df["Year"] = df["TransactionTime"].dt.year
df["Month"] = df["TransactionTime"].dt.strftime("%B")

print("\nFirst 5 Revenue Values:")
print(df[["NumberOfItemsPurchased", "CostPerItem", "Revenue"]].head())

# Save cleaned dataset
df.to_csv("../Data/cleaned_transaction_data.csv", index=False)

print("\n✅ Cleaned dataset saved successfully!")