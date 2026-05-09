import pandas as pd

# Load dataset
df = pd.read_csv("data/DataCoSupplyChainDataset.csv", encoding="latin1")

# Select important columns for analytics project
selected_columns = [
    "Type",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Benefit per order",
    "Sales per customer",
    "Delivery Status",
    "Late_delivery_risk",
    "Category Name",
    "Customer City",
    "Customer Country",
    "Customer Segment",
    "Customer State",
    "Department Name",
    "Market",
    "Order City",
    "Order Country",
    "Order Region",
    "Order State",
    "Order Status",
    "Product Name",
    "Product Price",
    "shipping date (DateOrders)",
    "Shipping Mode"
]

df_clean = df[selected_columns].copy()

# Rename columns for easy SQL/Power BI use
df_clean.columns = [
    "payment_type",
    "actual_shipping_days",
    "scheduled_shipping_days",
    "profit_per_order",
    "sales_per_customer",
    "delivery_status",
    "late_delivery_risk",
    "category_name",
    "customer_city",
    "customer_country",
    "customer_segment",
    "customer_state",
    "department_name",
    "market",
    "order_city",
    "order_country",
    "order_region",
    "order_state",
    "order_status",
    "product_name",
    "product_price",
    "shipping_date",
    "shipping_mode"
]

# Convert date column
df_clean["shipping_date"] = pd.to_datetime(df_clean["shipping_date"], errors="coerce")

# Create delay days column
df_clean["delay_days"] = df_clean["actual_shipping_days"] - df_clean["scheduled_shipping_days"]

# Create delay flag
df_clean["is_delayed"] = df_clean["delay_days"].apply(lambda x: 1 if x > 0 else 0)

# Remove duplicate rows
df_clean = df_clean.drop_duplicates()

# Save cleaned file
df_clean.to_csv("data/cleaned_supply_chain.csv", index=False)

print("Cleaned dataset created successfully!")
print("Shape:", df_clean.shape)
print(df_clean.head())