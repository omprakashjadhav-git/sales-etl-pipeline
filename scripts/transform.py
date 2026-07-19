# import pandas as pd

# # Read the Excel file
# df = pd.read_excel("../data/sales_data.xlsx")

# print("Original Dataset:\n")
# print(df)

# # Check for duplicate rows
# duplicates = df.duplicated().sum()

# print("\nNumber of duplicate rows:", duplicates)

# import pandas as pd

# # Read Excel file
# df = pd.read_excel("../data/sales_data.xlsx")

# print("Original Dataset:\n")
# print(df)

# # Check duplicate rows
# duplicates = df.duplicated().sum()
# print("\nNumber of duplicate rows:", duplicates)

# # Remove duplicate rows
# df = df.drop_duplicates()

# print("\nDataset after removing duplicates:")
# print(df)

#now a total amount column
# import pandas as pd

# # Read Excel file
# df = pd.read_excel("../data/sales_data.xlsx")

# print("Original Dataset:\n")
# print(df)

# # Check duplicate rows
# duplicates = df.duplicated().sum()
# print("\nNumber of duplicate rows:", duplicates)

# # Remove duplicate rows
# df = df.drop_duplicates()

# # Create a new column
# df["Total_Amount"] = df["Quantity"] * df["Price"]

# print("\nDataset after adding Total_Amount:\n")
# print(df)

##check the data types
import pandas as pd

# Read Excel file
df = pd.read_excel("../data/sales_data.xlsx")

print("Original Dataset:\n")
print(df)

# Check duplicate rows
duplicates = df.duplicated().sum()
print("\nNumber of duplicate rows:", duplicates)

# Remove duplicate rows
df = df.drop_duplicates()

# Create Total_Amount column
df["Total_Amount"] = df["Quantity"] * df["Price"]

print("\nDataset after adding Total_Amount:\n")
print(df)

# Check data types
print("\nData Types:")
print(df.dtypes)

# Save cleaned data
df.to_excel("../data/cleaned_sales_data.xlsx", index=False)

print("\nCleaned data saved successfully!")