import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import style

# Set plot style
style.use("ggplot")

# Load dataset
df = pd.read_csv("retail_sales_data.csv")

# ===================== DATA CLEANING =====================
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Convert to datetime
df["OrderDate"] = df["OrderDate"].astype(str).str.strip()
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors='coerce')
df.dropna(subset=["OrderDate"], inplace=True)

# Extract time components
df["OrderTime"] = df["OrderDate"].dt.time
df["Hour"] = df["OrderDate"].dt.hour
df["Minute"] = df["OrderDate"].dt.minute

# Clean string columns
df["Region"] = df["Region"].str.strip().str.title()
df["ProductCategory"] = df["ProductCategory"].str.strip().str.title()

# ===================== KPIs =====================
def total_orders():
    return df["OrderDate"].count()

def unique_customers():
    return df["CustomerID"].nunique()

def total_revenue():
    return df["TotalPrice"].sum()

def average_order_value():
    return df["TotalPrice"].mean()

def top_five_orders():
    return df.sort_values("TotalPrice", ascending=False).head(5)

# Display KPIs
print("📦 Total Orders:", total_orders())
print("🧍 Unique Customers:", unique_customers())
print("💰 Total Revenue: $", round(total_revenue(), 2))
print("📉 Average Order Value: $", round(average_order_value(), 2))
print("🏆 Top 5 Highest Orders:\n", top_five_orders()[["CustomerID", "TotalPrice"]])

# ===================== MONTHLY SALES =====================
df["Month"] = df["OrderDate"].dt.month
df["MonthName"] = df["OrderDate"].dt.month_name()

monthly_sales = df.groupby("MonthName")["TotalPrice"].sum()
monthly_sales = monthly_sales.reindex([
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
])

plt.figure(figsize=(10, 6))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("🗓️ Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ===================== REVENUE BY REGION =====================
region_rev = df.groupby("Region")["TotalPrice"].sum()
plt.figure(figsize=(8, 5))
plt.bar(region_rev.index, region_rev.values, color="skyblue")
plt.title("🏘️ Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# ===================== REVENUE BY CATEGORY =====================
category_rev = df.groupby("ProductCategory")["TotalPrice"].sum()
plt.figure(figsize=(8, 5))
plt.bar(category_rev.index, category_rev.values, color="black")
plt.title("🛒 Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# ===================== UNIQUE CUSTOMERS BY REGION =====================
unique_by_region = df.groupby("Region")["CustomerID"].nunique()
most_region = unique_by_region.idxmax()
print(f"\n🎯 Region with Most Unique Customers: {most_region} ({unique_by_region[most_region]} customers)")

# ===================== AVERAGE ORDER BY REGION =====================
print("\n📦 Average Order Quantity by Region:")
print(df.groupby("Region")["Quantity"].mean().round(2))

# ===================== TOP CATEGORY =====================
top_category = category_rev.idxmax()
print(f"\n🏅 Top Revenue-Generating Category: {top_category}")

# ===================== SAVE CLEANED DATA =====================
df.to_csv("retail_sales_data_cleaned.csv", index=False)
print("\n✅ Cleaned dataset saved as 'retail_sales_data_cleaned.csv'")
