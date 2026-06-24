import pandas as pd

# ============================================================
# RETAIL SUPPLY CHAIN ANALYTICS
# DATA CLEANING SCRIPT
# ============================================================

print("=" * 70)
print("RETAIL SUPPLY CHAIN ANALYTICS - DATA CLEANING")
print("=" * 70)

# ============================================================
# LOAD DATASET
# ============================================================

file_path = "data/raw/Retail-Supply-Chain-Sales-Dataset.xlsx"

df = pd.read_excel(file_path)

print("\nDataset Loaded Successfully")

# ============================================================
# INITIAL DATASET INFO
# ============================================================

print("\n" + "=" * 70)
print("INITIAL DATASET INFORMATION")
print("=" * 70)

print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# ============================================================
# MISSING VALUES CHECK
# ============================================================

print("\n" + "=" * 70)
print("MISSING VALUES CHECK")
print("=" * 70)

missing_values = df.isnull().sum()

print(missing_values)

total_missing = missing_values.sum()

print(f"\nTotal Missing Values : {total_missing}")

# ============================================================
# DUPLICATE RECORD CHECK
# ============================================================

print("\n" + "=" * 70)
print("DUPLICATE RECORD CHECK")
print("=" * 70)

duplicate_count = df.duplicated().sum()

print(f"Duplicate Records Found : {duplicate_count}")

# ============================================================
# REMOVE DUPLICATES
# ============================================================

rows_before = df.shape[0]

df = df.drop_duplicates()

rows_after = df.shape[0]

removed_duplicates = rows_before - rows_after

print(f"Duplicates Removed : {removed_duplicates}")

# ============================================================
# DATA TYPE VALIDATION
# ============================================================

print("\n" + "=" * 70)
print("DATA TYPE VALIDATION")
print("=" * 70)

print(df.dtypes)

# ============================================================
# DATE VALIDATION
# ============================================================

print("\n" + "=" * 70)
print("DATE VALIDATION")
print("=" * 70)

print(f"Order Date Min : {df['Order Date'].min()}")
print(f"Order Date Max : {df['Order Date'].max()}")

print(f"Ship Date Min  : {df['Ship Date'].min()}")
print(f"Ship Date Max  : {df['Ship Date'].max()}")

# ============================================================
# NUMERICAL COLUMN CHECK
# ============================================================

print("\n" + "=" * 70)
print("NUMERICAL COLUMN SUMMARY")
print("=" * 70)

numerical_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

print(df[numerical_columns].describe())

# ============================================================
# CLEAN DATASET SAVE
# ============================================================

output_file = "data/processed/cleaned_retail_supply_chain.xlsx"

df.to_excel(output_file, index=False)

print("\n" + "=" * 70)
print("DATASET SAVED SUCCESSFULLY")
print("=" * 70)

print(f"Output File : {output_file}")

# ============================================================
# CLEANING SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("DATA CLEANING SUMMARY")
print("=" * 70)

print(f"Original Rows     : {rows_before}")
print(f"Final Rows        : {rows_after}")
print(f"Duplicates Removed: {removed_duplicates}")
print(f"Missing Values    : {total_missing}")

print("\nCleaning Completed Successfully")

print("\n" + "=" * 70)
print("END OF DATA CLEANING PROCESS")
print("=" * 70)