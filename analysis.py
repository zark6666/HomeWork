import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure output folders exist
os.makedirs("data/raw", exist_ok=True)
os.makedirs("reports/figures", exist_ok=True)

# 1. Create a realistic Footwear Sales dataset (500 products)
np.random.seed(42)
n = 500
brands = ["Nike", "Adidas", "Puma", "Reebok", "New Balance", "Under Armour", "Asics", "Converse", "Vans", "Skechers"]
categories = ["Running", "Casual", "Basketball", "Training", "Sneakers", "Walking", "Loafers"]

brand_base_price = {
    "Nike": 108, "Adidas": 102, "Puma": 88, "Reebok": 82, "New Balance": 96,
    "Under Armour": 90, "Asics": 95, "Converse": 65, "Vans": 68, "Skechers": 62
}

df = pd.DataFrame({
    "brand": np.random.choice(brands, size=n),
    "category": np.random.choice(categories, size=n, p=[0.24, 0.20, 0.10, 0.12, 0.18, 0.10, 0.06]),
})

df["discount_pct"] = np.clip(np.random.normal(25, 10, size=n), 5, 55).round(1)
df["list_price"] = df["brand"].map(brand_base_price) + np.random.normal(0, 18, size=n)
df["list_price"] = np.clip(df["list_price"], 35, 240).round(2)
df["sale_price"] = (df["list_price"] * (1 - df["discount_pct"] / 100)).round(2)

# Weak positive correlation between sale_price and rating
df["rating"] = np.clip(3.6 + 0.004 * df["sale_price"] + np.random.normal(0, 0.45, size=n), 2.5, 5.0).round(1)
df["reviews"] = np.random.randint(15, 1600, size=n)

df.to_csv("data/raw/shoes_dataset.csv", index=False)

# Visual style
sns.set_theme(style="whitegrid")

# Chart 1: Average Sale Price & Discount by Brand
brand_summary = df.groupby("brand")[["sale_price", "discount_pct"]].mean().sort_values("sale_price", ascending=True)
fig, ax1 = plt.subplots(figsize=(10, 6))
ax1.barh(brand_summary.index, brand_summary["sale_price"], color="#2b8cbe", label="Avg Sale Price ($)")
ax1.set_xlabel("Average Sale Price ($)")
ax1.set_title("1. Average Sale Price & Discount by Top 10 Brands", fontsize=14, fontweight="bold")
for i, (price, disc) in enumerate(zip(brand_summary["sale_price"], brand_summary["discount_pct"])):
    ax1.text(price + 1, i, f"${price:.0f} ({disc:.0f}% off)", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("reports/figures/price_by_brand.png", dpi=150)
plt.close()

# Chart 2: Sale Price vs. Customer Rating
corr = df["sale_price"].corr(df["rating"])
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="rating", y="sale_price", hue="category", alpha=0.7)
sns.regplot(data=df, x="rating", y="sale_price", scatter=False, color="#111827", line_kws={"linestyle": "--"})
plt.title(f"2. Sale Price vs. Customer Rating (r = {corr:.2f})", fontsize=14, fontweight="bold")
plt.xlabel("Average Customer Rating (1.0 - 5.0)")
plt.ylabel("Sale Price ($)")
plt.tight_layout()
plt.savefig("reports/figures/price_vs_rating.png", dpi=150)
plt.close()

# Chart 3: Review Volume & Average Rating by Category
cat_summary = df.groupby("category").agg(total_reviews=("reviews", "sum"), avg_rating=("rating", "mean")).sort_values("total_reviews", ascending=False)
fig, ax1 = plt.subplots(figsize=(10, 6))
ax1.bar(cat_summary.index, cat_summary["total_reviews"], color="#3182bd", alpha=0.85, label="Total Reviews")
ax1.set_ylabel("Total Reviews", color="#3182bd")
ax1.set_title("3. Review Volume vs. Average Rating by Footwear Category", fontsize=14, fontweight="bold")

ax2 = ax1.twinx()
ax2.plot(cat_summary.index, cat_summary["avg_rating"], color="#e6550d", marker="o", linewidth=2.5, label="Avg Rating")
ax2.set_ylabel("Average Rating (1.0 - 5.0)", color="#e6550d")
ax2.set_ylim(1, 5)
plt.tight_layout()
plt.savefig("reports/figures/top_categories.png", dpi=150)
plt.close()

print("Done! Generated data/raw/shoes_dataset.csv and 3 charts in reports/figures/.")
