import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../Task1_WebScraping/books_dataset.csv")
df["Price_num"] = df["Price"].str.replace("£", "").astype(float)

rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_num"] = df["Rating"].map(rating_map)

plt.figure(figsize=(8, 5))
sns.boxplot(x="Rating_num", y="Price_num", data=df)
plt.title("Price by Rating")
plt.xlabel("Rating (1-5)")
plt.ylabel("Price (£)")
plt.savefig("chart1_price_by_rating.png", dpi=150)
plt.close()

plt.figure(figsize=(6, 6))
df["Rating_num"].value_counts().sort_index().plot(
    kind="pie", autopct="%1.1f%%", startangle=90
)
plt.title("Rating Share")
plt.ylabel("")
plt.savefig("chart2_rating_share.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
sns.histplot(df["Price_num"], bins=20, kde=True)
plt.title("Price Distribution")
plt.xlabel("Price (£)")
plt.savefig("chart3_price_distribution.png", dpi=150)
plt.close()

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
sns.boxplot(x="Rating_num", y="Price_num", data=df, ax=axes[0, 0])
axes[0, 0].set_title("Rating vs Price")

df["Rating_num"].value_counts().sort_index().plot(
    kind="bar", ax=axes[0, 1], color="steelblue"
)
axes[0, 1].set_title("Rating Distribution")

sns.histplot(df["Price_num"], bins=15, kde=True, ax=axes[1, 0])
axes[1, 0].set_title("Price Distribution")

df.groupby("Rating_num")["Price_num"].mean().plot(
    kind="line", marker="o", ax=axes[1, 1], color="coral"
)
axes[1, 1].set_title("Average Price by Rating")

plt.tight_layout()
plt.savefig("dashboard_overview.png", dpi=150)
plt.close()

print("All charts saved successfully.")