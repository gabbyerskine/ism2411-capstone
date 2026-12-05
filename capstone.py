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