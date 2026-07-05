import pandas as pd

# Read the dataset
df = pd.read_csv("../Data/transaction_data.csv")

# Display all columns
pd.set_option('display.max_columns', None)

print("=" * 50)
print("1. FIRST 5 ROWS")
print("=" * 50)
print(df.head())

print("\n" + "=" * 50)
print("2. DATASET SHAPE")
print("=" * 50)
print(df.shape)

print("\n" + "=" * 50)
print("3. COLUMN NAMES")
print("=" * 50)
print(df.columns)

print("\n" + "=" * 50)
print("4. DATASET INFORMATION")
print("=" * 50)
df.info()

print("\n" + "=" * 50)
print("5. MISSING VALUES")
print("=" * 50)
print(df.isnull().sum())

print("\n" + "=" * 50)
print("6. STATISTICAL SUMMARY")
print("=" * 50)
print(df.describe())