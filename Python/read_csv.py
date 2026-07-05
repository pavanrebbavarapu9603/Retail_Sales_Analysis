import pandas as pd
df = pd.read_csv("../Data/transaction_data.csv")
pd.set_option('display.max_columns', None)
print(df.head())