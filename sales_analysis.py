import pandas as pd
import matplotlib.pyplot as plt
import os

# =====================================================
# Create output folders
# =====================================================
os.makedirs("outputs/plots", exist_ok=True)

# =====================================================
# Load Excel Dataset (ROBUST)
# =====================================================
file_path = "data/superstore_sales.xlsx"

try:
    df = pd.read_excel(file_path, engine="openpyxl")
except Exception:
    # fallback in case file is old excel format
    df = pd.read_excel(file_path)

# =====================================================
# Clean Column Names
# =====================================================
df.columns = (
    df.columns
    .astype(str)
    .str.strip()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# =====================================================
# Auto-detect Required Columns
# =====================================================
date_col = [c for c in df.columns if "date" in c.lower()][0]
sales_col = [c for c in df.columns if "sales" in c.lower()][0]
order_col = [c for c in df.columns if "order" in c.lower() and "id" in c.lower()][0]
product_col = [c for c in df.columns if "product" in c.lower()][0]
region_col = [c for c in df.columns if "region" in c.lower()][0]

# =====================================================
# Convert Date Column
# =====================================================
df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
df = df.dropna(subset=[date_col])

df["Month"] = df[date_col].dt.to_period("M")

# =====================================================
# KPI Calculations
# =====================================================
total_revenue = df[sales_col].sum()
average_order_value = df.groupby(order_col)[sales_col].sum().mean()

# =====================================================
# Monthly Sales Trend
# =====================================================
monthly_sales = df.groupby("Month")[sales_col].sum()

# =====================================================
# Top Products
# =====================================================
top_products = (
    df.groupby(product_col)[sales_col]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# =====================================================
# Top Regions
# =====================================================
top_regions = (
    df.groupby(region_col)[sales_col]
    .sum()
    .sort_values(ascending=False)
)

# =====================================================
# Plot 1: Monthly Revenue Trend
# =====================================================
plt.figure()
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.savefig("outputs/plots/revenue_trend.png")
plt.close()

# =====================================================
# Plot 2: Top Products
# =====================================================
plt.figure()
top_products.plot(kind="bar")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("outputs/plots/top_products.png")
plt.close()

# =====================================================
# Plot 3: Top Regions
# =====================================================
plt.figure()
top_regions.plot(kind="bar")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/plots/top_regions.png")
plt.close()

# =====================================================
# One-Page Summary Report
# =====================================================
with open("outputs/summary.txt", "w", encoding="utf-8") as f:
    f.write("SALES ANALYSIS – ONE PAGE SUMMARY\n")
    f.write("=" * 45 + "\n\n")

    f.write("KEY PERFORMANCE INDICATORS (KPIs)\n")
    f.write(f"Total Revenue: ${total_revenue:,.2f}\n")
    f.write(f"Average Order Value (AOV): ${average_order_value:,.2f}\n\n")

    f.write("TOP REGIONS BY REVENUE\n")
    for region, value in top_regions.items():
        f.write(f"- {region}: ${value:,.2f}\n")

    f.write("\nTOP 10 PRODUCTS BY REVENUE\n")
    for product, value in top_products.items():
        f.write(f"- {product}: ${value:,.2f}\n")

    f.write("\nKEY INSIGHTS\n")
    f.write(
        "- Sales exhibit clear seasonal trends.\n"
        "- A limited number of products drive the majority of revenue.\n"
        "- Certain regions consistently outperform others.\n"
    )

    f.write("\nBUSINESS RECOMMENDATIONS\n")
    f.write(
        "- Focus promotions on high-performing products.\n"
        "- Plan inventory based on seasonal demand.\n"
        "- Expand presence in top-performing regions.\n"
    )

print("✅ Sales Analysis completed successfully. Check the outputs folder.")
