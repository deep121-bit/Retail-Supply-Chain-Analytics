import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/processed/cleaned_retail_supply_chain.csv")

print("Dataset Loaded Successfully")

# =========================
# DATE CONVERSION
# =========================
df['Order Date'] = pd.to_datetime(df['Order Date'])

# =========================
# MONTHLY SALES AGGREGATION
# =========================
monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum()

monthly_sales = monthly_sales.reset_index()
monthly_sales['Order Date'] = monthly_sales['Order Date'].astype(str)

# =========================
# FORECAST (MOVING AVERAGE)
# =========================
monthly_sales['Forecast'] = monthly_sales['Sales'].rolling(window=3).mean()

print("\nLast 10 Records:")
print(monthly_sales.tail(10))

# =========================
# PLOT ACTUAL vs FORECAST
# =========================
plt.figure(figsize=(10, 5))

plt.plot(monthly_sales['Order Date'], monthly_sales['Sales'], label='Actual Sales', marker='o')
plt.plot(monthly_sales['Order Date'], monthly_sales['Forecast'], label='Forecast (MA-3)', linestyle='--')

plt.title("Monthly Sales vs Forecast")
plt.xlabel("Order Date (Month)")
plt.ylabel("Sales")

plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.show()

# =========================
# SAVE OUTPUT FOR POWER BI
# =========================
monthly_sales.to_csv("data/processed/forecast_output.csv", index=False)

print("\nForecast file saved successfully!")