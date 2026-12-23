# Converting csv to JSON and Parquet and printing the size of each file in KB.

# imports
import os
import pandas as pd

# main program
df = pd.read_csv("sales.csv")
df.to_json("sales.json", orient="records", lines=True)
df.to_parquet("sales.parquet", index=False)
for f in ["sales.csv", "sales.json", "sales.parquet"]:
    print(f, round(os.path.getsize(f) / 1024), "KB")