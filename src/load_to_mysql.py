import pandas as pd
import mysql.connector

# =========================
# LOAD CSV
# =========================

df = pd.read_csv("data/processed/cleaned_retail_supply_chain.csv")

print("CSV Loaded Successfully")
print(f"Rows: {df.shape[0]}")

# =========================
# MYSQL CONNECTION
# =========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",   # 👈 yaha apna MySQL password dalna
    database="retail_supply_chain"
)

cursor = conn.cursor()

# =========================
# INSERT QUERY
# =========================

insert_query = """
INSERT INTO retail_sales (
    row_id, order_id, order_date, ship_date, ship_mode,
    customer_id, customer_name, segment,
    country, city, state, postal_code, region,
    retail_sales_people,
    product_id, category, sub_category, product_name,
    returned,
    sales, quantity, discount, profit
) VALUES (%s, %s, %s, %s, %s,
          %s, %s, %s,
          %s, %s, %s, %s, %s,
          %s,
          %s, %s, %s, %s,
          %s,
          %s, %s, %s, %s)
"""

# =========================
# INSERT DATA ROW BY ROW
# =========================

data = []

for _, row in df.iterrows():
    data.append(tuple(row))

cursor.executemany(insert_query, data)
conn.commit()

print("Data Loaded Successfully into MySQL")

# =========================
# CLOSE CONNECTION
# =========================

cursor.close()
conn.close()

print("Connection Closed")