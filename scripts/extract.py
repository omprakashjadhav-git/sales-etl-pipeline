import pandas as pd

# Read the Excel file
df = pd.read_excel("../data/sales_data.xlsx")

# Display the data
print(df)

# Display basic information
print("\nDataset Information:")
print(df.info())