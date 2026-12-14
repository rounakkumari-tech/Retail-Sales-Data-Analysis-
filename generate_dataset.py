
import numpy as np
import csv
import os

# 1. Create random generator
rng = np.random.default_rng(42)

# 2. Dataset size
n = 4985

# 3. Product information
products = np.array([
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Headphones", "Mobile",
    "Tablet", "Printer", "Desk Chair",
    "Office Table", "USB Drive", "Speaker",
    "Webcam", "Router", "Power Bank"
])

categories = np.array([
    "Electronics", "Accessories", "Accessories",
    "Electronics", "Accessories", "Electronics",
    "Electronics", "Electronics", "Furniture",
    "Furniture", "Accessories", "Electronics",
    "Accessories", "Electronics", "Accessories"
])

regions = np.array([
    "North", "South", "East", "West", "Central"
])

payment_modes = np.array([
    "Cash", "Credit Card", "Debit Card", "UPI", "Net Banking"
])

# 4. Generate transaction data
order_ids = np.arange(1001, 1001 + n)

customer_ids = rng.integers(10001, 10502, n)

product_indices = rng.integers(0, len(products), n)

product_names = products[product_indices]
product_categories = categories[product_indices]

region_data = rng.choice(regions, n)
payment_data = rng.choice(payment_modes, n)

quantity = rng.integers(1, 11, n)

# Generate prices based on product
unit_price = rng.integers(100, 50001, n)

cost_price = np.round(
    unit_price * rng.uniform(0.50, 0.80, n), 2
)

discount = rng.choice(
    [0, 0.05, 0.10, 0.15, 0.20], n
)

# 5. Generate random dates
start_date = np.datetime64("2025-01-01")
random_days = rng.integers(0, 365, n)

dates = start_date + random_days.astype("timedelta64[D]")

# 6. Create transaction records
records = []

for i in range(n):
    records.append([
        int(order_ids[i]),
        str(dates[i]),
        int(customer_ids[i]),
        product_names[i],
        product_categories[i],
        region_data[i],
        int(quantity[i]),
        int(unit_price[i]),
        float(cost_price[i]),
        float(discount[i]),
        payment_data[i]
    ])

# 7. Add some duplicate records
duplicate_indices = rng.choice(n, 15, replace=False)

for idx in duplicate_indices:
    records.append(records[idx].copy())

# 8. Add missing values
for idx in rng.choice(n, 20, replace=False):
    records[idx][5] = ""

for idx in rng.choice(n, 15, replace=False):
    records[idx][7] = ""

# 9. Add unusual transactions (outliers)
records[10][6] = 150
records[20][7] = 250000

# 10. Save dataset as CSV
columns = [
    "Order_ID",
    "Date",
    "Customer_ID",
    "Product",
    "Category",
    "Region",
    "Quantity",
    "Unit_Price",
    "Cost_Price",
    "Discount",
    "Payment_Mode"
]

os.makedirs("dataset", exist_ok=True)

with open("dataset/retail_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(records)

print("Dataset created successfully!")
print("Total records:", len(records))
print("Total columns:", len(columns))
print("File location: dataset/retail_sales.csv")
