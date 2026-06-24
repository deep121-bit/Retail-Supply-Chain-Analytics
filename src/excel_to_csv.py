import pandas as pd

df = pd.read_excel(
    "data/processed/cleaned_retail_supply_chain.xlsx"
)

df.to_csv(
    "data/processed/cleaned_retail_supply_chain.csv",
    index=False
)

print("CSV File Created Successfully")