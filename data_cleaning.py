import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("\n===== ORIGINAL DATA =====")
print(df)

# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df["Product"] = df["Product"].fillna("Unknown")
df["Category"] = df["Category"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")

df["Quantity"] = df["Quantity"].fillna(0)
df["Price"] = df["Price"].fillna(0)

# Convert date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove invalid dates
df = df.dropna(subset=["Date"])

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n===== CLEANED DATA =====")
print(df)

# Save cleaned dataset
df.to_csv("output/cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")