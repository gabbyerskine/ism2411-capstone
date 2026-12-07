# ism2411-capstone

Author: Gabby Erskine

# Small-Business Loan Portfolio Analysis

## Project Overview

This project analyzes a small-business loan portfolio from a Florida community bank to understand which loans are profitable and which ones result in financial losses. The goal is to examine how factors such as credit scores, industries, loan amounts, and interest rates relate to loan performance and bank profitability.

## Dataset

The dataset contains information on individual small-business loans. Each row represents one loan and includes 11 columns:

- `loan_id`: Unique loan identification number
- `application_date`: Date the business applied for the loan
- `industry`: Industry the business operates in
- `region`: Geographic region in Florida
- `loan_amount`: Amount borrowed
- `interest_rate`: Annual interest rate
- `term_months`: Length of the loan in months
- `credit_score`: Business owner's credit score
- `employees`: Number of employees
- `loan_status`: Current, Paid Off, Late, or Default
- `profit`: Amount earned or lost by the bank

## Questions Being Analyzed

1. How does the default rate change as credit scores fall?
2. Which industries make the bank money, and which lose it?
3. Do riskier borrowers pay enough extra interest to cover the losses?

## Data Cleaning

The dataset was cleaned using Python and pandas. The following changes were made:

- Standardized column names by converting them to lowercase and replacing spaces with underscores.
- Removed extra spaces and standardized industry names.
- Corrected spelling errors in the industry categories.
- Converted application dates into datetime format. Invalid and missing dates were left as missing values.
- Removed dollar signs and commas from loan amounts and profit values and converted them into numeric data types.
- Preserved negative profit values because they represent losses for the bank.
- Removed 40 duplicate rows.
- Replaced three impossible employee values of 9,999 with missing values.
- Replaced missing region values with "Unknown".
- Left missing credit scores as missing because their actual values could not be determined.

After removing duplicates, the dataset contained 4,960 rows.

## Tools Used

- Python
- pandas
- Matplotlib
- Seaborn
- Visual Studio Code
- GitHub

## How to Run

Run the following command in the project terminal:

```bash
python3 capstone.py
```

## Results and Findings

Analysis and findings will be added after completing the three project questions.