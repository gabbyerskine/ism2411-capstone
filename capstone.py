import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Display updated column names
print(df.columns)

# Clean industry names
df["industry"] = df["industry"].str.strip().str.title()

# Check industry categories
print(df["industry"].value_counts())

# Fix industry spelling errors
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# Display corrected categories
print(df["industry"].value_counts())

# Check for missing values
print("Missing values:")
print(df.isnull().sum())

# Check for duplicate rows
print("Duplicate rows:", df.duplicated().sum())


# Clean application dates
df["application_date"] = pd.to_datetime(
    df["application_date"],
    errors="coerce",
    format="mixed"
)

# Check the date column
print("\nApplication Date Results:")
print(df["application_date"].head(10))

# Count invalid or missing dates
print("Missing dates:", df["application_date"].isna().sum())


# Clean loan amounts
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert loan amounts into numbers
df["loan_amount"] = pd.to_numeric(
    df["loan_amount"],
    errors="coerce"
)

print("\nLoan Amount Results:")
print(df["loan_amount"].head())


# Clean profit values
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert profits into numbers
df["profit"] = pd.to_numeric(
    df["profit"],
    errors="coerce"
)

print("\nProfit Results:")
print(df["profit"].head())

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)