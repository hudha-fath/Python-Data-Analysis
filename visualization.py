import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("output/cleaned_sales_data.csv")

# Set chart style
sns.set_theme(style="whitegrid")

# Calculate sales by product
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Calculate sales by category
category_sales = df.groupby("Category")["Total_Sales"].sum()

# Calculate sales by date
daily_sales = df.groupby("Date")["Total_Sales"].sum()

# ==================================
# 1. BAR CHART
# ==================================

plt.figure(figsize=(10, 6))

product_sales.plot(kind="bar", color="skyblue")

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales Amount (Rs)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/product_sales.png")
plt.show()

# ==================================
# 2. PIE CHART
# ==================================

plt.figure(figsize=(8, 8))

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Category")

plt.savefig("output/category_sales.png")
plt.show()

# ==================================
# 3. LINE CHART
# ==================================

plt.figure(figsize=(10, 6))

plt.plot(
    daily_sales.index,
    daily_sales.values,
    marker="o"
)

plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales Amount (Rs)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/daily_sales.png")
plt.show()

# ==================================
# 4. HEATMAP
# ==================================

plt.figure(figsize=(8, 5))

correlation = df[["Quantity", "Price", "Total_Sales"]].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Sales Data Correlation")

plt.tight_layout()
plt.savefig("output/sales_heatmap.png")
plt.show()

print("\nAll charts generated successfully!")