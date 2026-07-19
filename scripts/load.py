import pandas as pd
from sqlalchemy import create_engine

# Read cleaned Excel file
df = pd.read_excel("../data/cleaned_sales_data.xlsx")

# Connect to MySQL
engine = create_engine(
    "mysql+pymysql://root:root@localhost/sales_etl"
)

# Load data into MySQL
df.to_sql(
    "sales",
    con=engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully!")