import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# E-commerce Sales Analysis
# ==========================================

# Create folder for saving charts
os.makedirs("visualizations", exist_ok=True)

# ------------------------------------------
# Load Dataset
# ------------------------------------------
try:
    df = pd.read_csv("data/sales_data.csv")
    print("✅ Dataset loaded successfully.")
except FileNotFoundError:
    print("❌ Error: 'sales_data.csv' not found in the data folder.")
    exit()

# ------------------------------------------
# Display First Five Records
# ------------------------------------------
print("\nFirst 5 Rows:")
print(df.head())

# ------------------------------------------
# Dataset Information
# ------------------------------------------
print("\nDataset Information:")
print(df.info())

# ------------------------------------------
# Check Missing Values
# ------------------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# ------------------------------------------
# Descriptive Statistics
# ------------------------------------------
print("\nSummary Statistics:")
print(df.describe())

# ------------------------------------------
# Basic Analysis
# ------------------------------------------
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
maximum_sale = df["Sales"].max()
minimum_sale = df["Sales"].min()

print("\n========== SALES SUMMARY ==========")
print(f"Total Sales   : {total_sales}")
print(f"Average Sales : {average_sales:.2f}")
print(f"Maximum Sale  : {maximum_sale}")
print(f"Minimum Sale  : {minimum_sale}")

# ------------------------------------------
# Category-wise Sales Analysis
# ------------------------------------------
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(category_sales)

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/sales_by_category.png")
plt.show()

# ------------------------------------------
# Monthly Sales Analysis
# ------------------------------------------
monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(8,5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.tight_layout()
plt.savefig("visualizations/monthly_sales.png")
plt.show()

# ------------------------------------------
# Pie Chart
# ------------------------------------------
plt.figure(figsize=(7,7))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Category")
plt.ylabel("")

plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.show()

# ------------------------------------------
# Insights
# ------------------------------------------
best_category = category_sales.idxmax()

print("\n========== INSIGHTS ==========")
print(f"Best Selling Category : {best_category}")
print(f"Total Sales           : {total_sales}")
print(f"Average Sales         : {average_sales:.2f}")

print("\n✅ Analysis completed successfully!")
print("Charts have been saved in the 'visualizations' folder.")
