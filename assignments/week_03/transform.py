# Prints 981 clean rows, a table of orders by region,
# and saves sales_clean.csv.

# Imports
import pandas as pd

# Main program
# Clean and join
df = pd.read_csv("sales_raw.csv")
df = df.drop_duplicates()
df["city"] = df["city"].str.strip().str.title()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df = df.dropna(subset=["amount"])
df["amount"] = df["amount"].astype(int)
cities = pd.read_csv("cities.csv")
weather = pd.read_json("weather.json")
out = df.merge(cities, on="city", how="left")
out = out.merge(weather, on="city", how="left")
print(len(out), "clean rows")

# Three quality checks, then aggregate and save
assert out["order_id"].is_unique, "Duplicate order_id"
assert out["amount"].between(1, 100000).all(), "Bad amount"
assert out["region"].notna().all(), "Unknown city"
print(out.groupby("region")["amount"].agg(["count", "sum"]))
out.to_csv("sales_clean.csv", index=False)