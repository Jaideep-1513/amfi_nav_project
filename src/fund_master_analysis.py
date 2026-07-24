import pandas as pd

# Read the CSV file
df = pd.read_csv("data/raw/01_fund_master.csv")

# Show first 5 rows
print(df.head())

# Show column names
print(df.columns)

# Print unique values
print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Sub Categories:")
print(df["sub_category"].unique())

print("\nUnique Risk Grades:")
print(df["risk_grade"].unique())
