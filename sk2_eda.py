import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../Task1_WebScraping/books_dataset.csv")

print("=== Shape ===")
print(df.shape)
print("\n=== Missing Values ===")
print(df.isnull().sum())
print("\n=== Duplicates ===")
print(df.duplicated().sum())

df["Price_num"] = df["Price"].str.replace("£", "").astype(float)

print("\n=== Price Stats ===")
print(df["Price_num"].describe())
print("\n=== Rating Counts ===")
print(df["Rating"].value_counts())

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].hist(df["Price_num"], bins=20, edgecolor="black")
axes[0].set_title("Book Price Distribution")
axes[0].set_xlabel("Price (£)")

df["Rating"].value_counts().plot(kind="bar", ax=axes[1])
axes[1].set_title("Rating Distribution")
axes[1].set_xlabel("Rating")

plt.tight_layout()
plt.savefig("eda_charts.png", dpi=150)
print("\nSaved eda_charts.png")