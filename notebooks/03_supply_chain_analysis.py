import pandas as pd

df = pd.read_csv("data/cleaned_supply_chain.csv")

print("===== CLEANED DATASET OVERVIEW =====")
print("Shape:", df.shape)
print(df.head())

print("\n===== DELIVERY STATUS COUNT =====")
print(df["delivery_status"].value_counts())

print("\n===== ON TIME VS DELAYED =====")
print(df["is_delayed"].value_counts())

print("\n===== DELAY PERCENTAGE =====")
delay_percentage = df["is_delayed"].mean() * 100
print(round(delay_percentage, 2), "% orders delayed")

print("\n===== AVERAGE DELAY BY SHIPPING MODE =====")
print(df.groupby("shipping_mode")["delay_days"].mean().sort_values(ascending=False))

print("\n===== TOP 10 REGIONS BY DELAY RATE =====")
region_delay = df.groupby("order_region")["is_delayed"].mean().sort_values(ascending=False) * 100
print(region_delay.head(10))

print("\n===== TOP 10 COUNTRIES BY SALES =====")
country_sales = df.groupby("order_country")["sales_per_customer"].sum().sort_values(ascending=False)
print(country_sales.head(10))

print("\n===== TOP 10 PRODUCTS BY SALES =====")
product_sales = df.groupby("product_name")["sales_per_customer"].sum().sort_values(ascending=False)
print(product_sales.head(10))

print("\n===== PROFIT BY MARKET =====")
market_profit = df.groupby("market")["profit_per_order"].sum().sort_values(ascending=False)
print(market_profit)