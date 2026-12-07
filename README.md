# ism2411-capstone

[![Watch my capstone presentation](https://img.youtube.com/vi/ZyxHv3ODJ6M/0.jpg)](https://youtu.be/ZyxHv3ODJ6M)

**Capstone Presentation:** [Watch my video on YouTube](https://youtu.be/ZyxHv3ODJ6M)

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

Install the required packages:
`pip install pandas matplotlib seaborn`

Run the analysis:
`python3 capstone.py`

The script generates three charts and saves the cleaned dataset in the data folder.


## Results and Findings

### 1. Default Rates by Credit Score
The default rate increased as credit scores decreased. Borrowers with credit scores below 600 had a default rate of 27.34%, compared to only 3.30% for borrowers with scores of 750 or higher. This shows that lower credit scores are associated with a higher likelihood of default.

### 2. Profitability by Industry
Technology had the highest average profit per loan at $3,227.20, followed by Professional Services at $2,414.25 and Healthcare at $2,410.85. Restaurants had the largest average loss at $6,694.63 per loan. Construction, Retail, and Agriculture also had negative average profits.

### 3. Interest Rates and Loan Profitability
Borrowers with lower credit scores paid higher interest rates. However, the additional interest was not enough to cover the losses. Borrowers with scores below 600 paid an average interest rate of 14.38%, but still resulted in an average loss of $5,546.27 per loan. Borrowers with scores of 700 or higher had positive average profits.