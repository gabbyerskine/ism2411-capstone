"""
ISM2411 Capstone — Small-Business Loan Portfolio Analysis
Author: Gabby Erskine
Date: December 2026

Business Questions:
1. How does the default rate change as credit scores fall?
2. Which industries make the bank money, and which lose it?
3. Do riskier borrowers pay enough extra interest to cover the losses?

AI Disclosure:
No AI used
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the finance dataset
df = pd.read_csv("data/capstone_finance.csv")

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

# Check and remove duplicate rows
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Rows after removing duplicates:", len(df))
df["employees"] = df["employees"].astype("Int64")

# Replace impossible employee values with missing values
print("Invalid employee values:", (df["employees"] == 9999).sum())

df.loc[df["employees"] == 9999, "employees"] = pd.NA

# Replace missing regions with Unknown
df["region"] = df["region"].fillna("Unknown")

# Check for missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Check descriptive statistics for unusual values
print("\nDescriptive Statistics:")
print(df.describe().to_string())

# Data Cleaning Decisions:
# - Standardized column names to lowercase with underscores.
# - Removed extra spaces and standardized industry names.
# - Corrected "Resturants" to "Restaurants" and "Constrction" to "Construction".
# - Converted application dates to datetime format. Invalid and blank dates were left missing.
# - Removed dollar signs and commas from loan amounts and profit values.
# - Preserved negative profit values because they represent losses for the bank.
# - Removed 40 exact duplicate rows.
# - Replaced 3 impossible employee values (9999) with missing values.
# - Replaced missing region values with "Unknown".
# - Left missing credit scores as missing because they could not be reliably determined.

# Question 1: Default Rate and Credit Scores

# Check loan status categories
print("\nLoan Status Counts:")
print(df["loan_status"].value_counts())

# Check credit score range
print("\nCredit Score Range:")
print(df["credit_score"].describe())

# Group loans by credit score
df["credit_score_range"] = pd.cut(
    df["credit_score"],
    bins=[0, 599, 649, 699, 749, 850],
    labels=["Below 600", "600-649", "650-699", "700-749", "750+"]
)

# Calculate default rates by credit score range
default_rates = df.groupby(
    "credit_score_range",
    observed=False
)["loan_status"].apply(
    lambda x: (x == "Default").mean() * 100
)

print("\nDefault Rates by Credit Score:")
print(default_rates.round(2))

# Create chart for Question 1
plt.figure(figsize=(8, 5))

default_rates.plot(kind="bar")

plt.title("Default Rates by Credit Score")
plt.xlabel("Credit Score Range")
plt.ylabel("Default Rate (%)")

plt.tight_layout()
plt.savefig("charts/default_rates_by_credit_score.png", dpi=150, bbox_inches="tight")
plt.show()

# Default rates increase as credit scores decrease.

# Question 2: Profitability by Industry

# Calculate average profit for each industry
industry_profit = df.groupby("industry")["profit"].mean().sort_values()

print("\nAverage Profit by Industry:")
print(industry_profit.round(2))
# Create chart for Question 2
plt.figure(figsize=(10, 6))

industry_profit.plot(kind="bar")

plt.title("Average Loan Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Profit ($)")

plt.axhline(y=0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig("charts/profit_by_industry.png", dpi=150, bbox_inches="tight")
plt.show()

# Technology has the highest average profit, while Restaurants has the largest average loss.

# Question 3: Interest Rates and Loan Profitability

# Compare average interest rates and profits by credit score
risk_analysis = df.groupby(
    "credit_score_range",
    observed=False
).agg(
    average_interest_rate=("interest_rate", "mean"),
    average_profit=("profit", "mean")
)
# Create chart for Question 3
plt.figure(figsize=(9, 5))

risk_analysis["average_profit"].plot(kind="bar")

plt.title("Average Loan Profit by Credit Score")
plt.xlabel("Credit Score Range")
plt.ylabel("Average Profit ($)")

plt.axhline(y=0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig("charts/profit_by_credit_score.png", dpi=150, bbox_inches="tight")
plt.show()

# Borrowers with credit scores below 700 have negative average profits despite paying higher interest rates.

print("\nInterest Rates and Profit by Credit Score:")
print(risk_analysis.round(2))

# Save cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCapstone complete. Clean data saved to data/clean_data.csv")