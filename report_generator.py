
import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("output/cleaned_sales_data.csv")

# Calculate sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Basic analysis
total_revenue = df["Total_Sales"].sum()
average_revenue = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
total_orders = len(df)

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Category-wise sales
category_sales = df.groupby("Category")["Total_Sales"].sum()

# Generate report
report = f"""
========================================
       PYTHON DATA ANALYSIS REPORT
========================================

1. GENERAL INFORMATION

Total Orders: {total_orders}
Total Revenue: Rs. {total_revenue:,.2f}
Average Revenue: Rs. {average_revenue:,.2f}
Highest Sale: Rs. {highest_sale:,.2f}

----------------------------------------
2. PRODUCT-WISE SALES
----------------------------------------

{product_sales.to_string()}

----------------------------------------
3. CATEGORY-WISE SALES
----------------------------------------

{category_sales.to_string()}

========================================
          END OF REPORT
========================================
"""

# Save report
os.makedirs("output", exist_ok=True)

with open("output/sales_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print(report)
print("\nSales report generated successfully!")
