# ex10_netflix.py
# Netflix dataset analysis using pandas

import pandas as pd

df = pd.read_csv("netflix_titles.csv")

# Dataset overview
print("=== DATASET OVERVIEW ===")
print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")

# Movies vs TV Shows
print("\n=== CONTENT TYPE BREAKDOWN ===")
print(df["type"].value_counts())

# Top 10 countries by content volume
print("\n=== TOP 10 COUNTRIES ===")
print(df.dropna(subset=["country"])["country"].value_counts().head(10))

# Most recent titles
print("\n=== 5 MOST RECENT TITLES ===")
print(df.sort_values("release_year", ascending=False)[["title", "type", "country", "release_year"]].head(5))


