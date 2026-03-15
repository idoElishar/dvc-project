import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/apartments_prices.csv")

with open("reports/exploration.txt", "w", encoding="utf-8") as f:
    f.write(f"Number of rows: {len(df)}\n")
    f.write(f"Columns: {list(df.columns)}\n")
    f.write(f"Average size: {df['size'].mean()}\n")
    f.write(f"Average price: {df['price'].mean()}\n")
    f.write(f"Min price: {df['price'].min()}\n")
    f.write(f"Max price: {df['price'].max()}\n")

print("Exploration report created: reports/exploration.txt")