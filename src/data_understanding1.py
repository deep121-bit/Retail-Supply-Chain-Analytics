import pandas as pd


# Load Dataset


file_path = "data/raw/Retail-Supply-Chain-Sales-Dataset.xlsx"

df = pd.read_excel(file_path)

print("=" * 60)
print("DATASET LOADED SUCCESSFULLY")
print("=" * 60)


# Shape


print("\n1. DATASET SHAPE")
print("-" * 60)
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")


# Column Names


print("\n2. COLUMN NAMES")
print("-" * 60)

for i, col in enumerate(df.columns, start=1):
    print(f"{i}. {col}")


# Data Types


print("\n3. DATA TYPES")
print("-" * 60)
print(df.dtypes)


# Missing Values


print("\n4. MISSING VALUES")
print("-" * 60)
print(df.isnull().sum())


# Duplicate Records


print("\n5. DUPLICATE RECORDS")
print("-" * 60)
print(df.duplicated().sum())


# First 5 Rows


print("\n6. FIRST 5 ROWS")
print("-" * 60)
print(df.head())


# Last 5 Rows


print("\n7. LAST 5 ROWS")
print("-" * 60)
print(df.tail())


# Summary Statistics


print("\n8. SUMMARY STATISTICS")
print("-" * 60)
print(df.describe(include="all"))

print("\n" + "=" * 60)
print("DATA UNDERSTANDING COMPLETED")
print("=" * 60)