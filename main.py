import os
import pandas as pd
import matplotlib.pyplot as plt

# Create output folders
os.makedirs("images", exist_ok=True)

# Load dataset
df = pd.read_excel("data/coffee_sales.xlsx")

print("=" * 50)
print("☕ CoffeeVision")
print("=" * 50)

# Dataset Overview
print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())
# -----------------------
# Business Metrics
# -----------------------

# Revenue
df["Revenue"] = df["transaction_qty"] * df["unit_price"]

print(f"\n💰 Total Revenue: ${df['Revenue'].sum():,.2f}")

print(f"\n🛒 Total Transactions: {len(df):,}")

print(f"\n☕ Total Coffee Sold: {df['transaction_qty'].sum():,}")

print(f"\n💵 Average Order Value: ${df['Revenue'].mean():.2f}")

print("\n🏆 Top Selling Products:")

print(
    df.groupby("product_detail")["transaction_qty"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n💰 Highest Revenue Products:")

print(
    df.groupby("product_detail")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n🏪 Revenue by Store:")

print(
    df.groupby("store_location")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n🥤 Product Categories:")

print(
    df["product_category"]
    .value_counts()
)
# -----------------------
# Charts
# -----------------------

plt.figure(figsize=(8,5))

df.groupby("store_location")["Revenue"].sum().plot(
    kind="bar",
    color="#6F4E37"
)

plt.title("Revenue by Store", fontsize=16)
plt.xlabel("")
plt.ylabel("Revenue ($)")
plt.grid(axis="y", alpha=.3)

plt.tight_layout()
plt.savefig("images/store_revenue.png")
plt.close()
plt.figure(figsize=(10,6))

df["product_category"].value_counts().plot(
    kind="bar",
    color="#C19A6B"
)

plt.title("Product Categories", fontsize=16)
plt.xlabel("")
plt.ylabel("Sales")
plt.grid(axis="y", alpha=.3)

plt.tight_layout()
plt.savefig("images/product_categories.png")
plt.close()
plt.figure(figsize=(12,6))

df.groupby("product_detail")["Revenue"] \
    .sum() \
    .sort_values(ascending=False) \
    .head(10) \
    .plot(
        kind="bar",
        color="#8B4513"
    )

plt.title("Top Revenue Generating Products", fontsize=16)
plt.xlabel("")
plt.ylabel("Revenue ($)")
plt.grid(axis="y", alpha=.3)

plt.tight_layout()
plt.savefig("images/top_products.png")
plt.close()
plt.figure(figsize=(10,6))

df["unit_price"].plot(
    kind="hist",
    bins=20,
    color="#A0522D",
    edgecolor="black"
)

plt.title("Unit Price Distribution", fontsize=16)
plt.xlabel("Price ($)")
plt.ylabel("Frequency")
plt.grid(alpha=.3)

plt.tight_layout()
plt.savefig("images/unit_price_distribution.png")
plt.close()
plt.figure(figsize=(7,7))

df.groupby("store_location")["Revenue"] \
    .sum() \
    .plot(
        kind="pie",
        autopct="%1.1f%%"
    )

plt.ylabel("")
plt.title("Revenue Share by Store", fontsize=16)

plt.tight_layout()
plt.savefig("images/store_share.png")
plt.close()
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

daily_sales = (
    df.groupby("transaction_date")["Revenue"]
    .sum()
)

plt.figure(figsize=(14,5))

daily_sales.plot(
    color="#6F4E37",
    linewidth=2
)

plt.title("Daily Revenue Trend", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Revenue ($)")
plt.grid(alpha=.3)

plt.tight_layout()
plt.savefig("images/daily_revenue.png")
plt.close()
print("\n✅ Analysis Complete!")
print("📁 Charts saved in the images folder.")
with open("report.txt", "w") as f:

    f.write("COFFEEVISION SALES REPORT\n")
    f.write("=" * 40 + "\n\n")

    f.write(f"Total Revenue: ${df['Revenue'].sum():,.2f}\n")
    f.write(f"Total Transactions: {len(df):,}\n")
    f.write(f"Total Coffee Sold: {df['transaction_qty'].sum():,}\n")
    f.write(f"Average Order Value: ${df['Revenue'].mean():.2f}\n\n")

    f.write("Top Store:\n")
    f.write(
        str(
            df.groupby("store_location")["Revenue"]
            .sum()
            .idxmax()
        )
    )

    f.write("\n\nTop Product:\n")

    f.write(
        str(
            df.groupby("product_detail")["Revenue"]
            .sum()
            .idxmax()
        )
    )
    df.to_csv(
        "data/coffee_sales_cleaned.csv",
        index=False
    )

    print("📄 Report saved as report.txt")
    print("💾 Clean dataset exported successfully.")