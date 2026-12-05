import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the finance dataset
df = pd.read_csv("data/capstone_finance.csv")

# Display the first five rows
print(df.head())

# Display the number of rows and columns
print(df.shape)

# Display information about the dataset
print(df.info())