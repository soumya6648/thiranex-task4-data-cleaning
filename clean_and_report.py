import pandas as pd

INPUT = "task4_messy_data.csv"
OUTPUT = "task4_cleaned_data.csv"

df = pd.read_csv(INPUT)

# Remove duplicate records
df = df.drop_duplicates()

# Standardize text
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].astype("string").str.strip()

df["Region"] = df["Region"].str.title().fillna("Unknown")
df["Category"] = df["Category"].str.title().fillna("Unknown")
df["Product"] = df["Product"].fillna("Unknown")

# Convert numeric fields
for col in ["Quantity", "Unit_Price", "Sales", "Profit"]:
    df[col] = (
        df[col].astype("string")
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

# Validate dates
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

df.to_csv(OUTPUT, index=False)

summary = {
    "Total Records": len(df),
    "Total Sales": df["Sales"].sum(),
    "Total Profit": df["Profit"].sum(),
    "Total Quantity": df["Quantity"].sum(),
    "Average Sales": df["Sales"].mean()
}
print(summary)
