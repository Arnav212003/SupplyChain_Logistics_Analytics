import pandas as pd

df = pd.read_csv("data/cleaned_supply_chain.csv")

# Convert shipping date
df["shipping_date"] = pd.to_datetime(df["shipping_date"], errors="coerce")

# Create time columns for dashboard
df["year"] = df["shipping_date"].dt.year
df["month"] = df["shipping_date"].dt.month
df["month_name"] = df["shipping_date"].dt.month_name()
df["quarter"] = df["shipping_date"].dt.quarter

# Create delivery performance label
df["delivery_performance"] = df["is_delayed"].apply(
    lambda x: "Delayed" if x == 1 else "On Time / Early"
)

# Create profit status
df["profit_status"] = df["profit_per_order"].apply(
    lambda x: "Profit" if x >= 0 else "Loss"
)

# Create delay severity
def delay_severity(days):
    if days <= 0:
        return "No Delay"
    elif days <= 2:
        return "Minor Delay"
    elif days <= 5:
        return "Moderate Delay"
    else:
        return "Severe Delay"

df["delay_severity"] = df["delay_days"].apply(delay_severity)

# Save dashboard-ready file
df.to_csv("data/dashboard_supply_chain.csv", index=False)

print("Dashboard dataset created successfully!")
print("Shape:", df.shape)
print(df[[
    "shipping_date",
    "year",
    "month_name",
    "order_region",
    "shipping_mode",
    "sales_per_customer",
    "profit_per_order",
    "delay_days",
    "delivery_performance",
    "delay_severity"
]].head())