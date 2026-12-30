import numpy as np
import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("\nSALES DATA:")
print(df)

print("\nFIRST FIVE RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nSALES WITH TOTAL:")
print(df)

print("\nTOTAL REVENUE:")
print(df["Total_Sales"].sum())

print("\nAVERAGE REVENUE:")
print(df["Total_Sales"].mean())

print("\nHIGHEST SALE:")
print(df["Total_Sales"].max())