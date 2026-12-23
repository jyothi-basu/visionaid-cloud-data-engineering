# Creates sales.csv with 100,000 random orders.

# imports
import pandas as pd, numpy as np

# Main program
n = 100_000
df = pd.DataFrame({
    "order_id": range(1, n + 1),
    "city": np.random.choice(["Chennai","Mumbai","Delhi"], n),
    "amount": np.random.randint(100, 5000, n)})
df.to_csv("sales.csv", index=False)