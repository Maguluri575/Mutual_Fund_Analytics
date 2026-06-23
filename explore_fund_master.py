import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/01_fund_master.csv")

print("\n" + "="*50)
print("FUND MASTER EXPLORATION")
print("="*50)

# Print all column names
print("\nAvailable Columns:")
print(df.columns.tolist())

# Unique Fund Houses
print("\n===== UNIQUE FUND HOUSES =====")
print(df["fund_house"].unique())

# Unique Categories
print("\n===== UNIQUE CATEGORIES =====")
print(df["category"].unique())

# Unique Sub-Categories
print("\n===== UNIQUE SUB-CATEGORIES =====")
print(df["sub_category"].unique())

# Check whether risk column exists
if "risk_category" in df.columns:
    print("\n===== UNIQUE RISK CATEGORIES =====")
    print(df["risk_category"].unique())

elif "risk_grade" in df.columns:
    print("\n===== UNIQUE RISK GRADES =====")
    print(df["risk_grade"].unique())

else:
    print("\nNo Risk Category / Risk Grade column found.")

print("\nTotal Fund Houses:", df["fund_house"].nunique())
print("Total Categories:", df["category"].nunique())
print("Total Sub-Categories:", df["sub_category"].nunique())