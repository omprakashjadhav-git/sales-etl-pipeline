# Sales ETL Pipeline using Python, Pandas & MySQL

## Project Overview

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Python, Pandas, and MySQL.

The pipeline extracts sales data from an Excel file, performs basic data cleaning and transformation, and loads the processed data into a MySQL database. It also includes SQL queries to analyze the loaded data.

This project was built to practice real-world Data Engineering concepts such as ETL, data processing, and SQL analysis.

## Technologies Used

- Python
- Pandas
- OpenPyXL
- MySQL
- MySQL Workbench
- SQLAlchemy
- VS Code

## Project Structure

```text
sales-etl-pipeline/
│
├── data/
│   └── sales_data.xlsx
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── screenshots/
│   ├── select_all_sales.png
│   ├── row_count.png
│   ├── customer_total_spending.png
│   ├── category_sales.png
│   ├── top_products.png
│   ├── sales_by_date.png
│   ├── electronics_sales.png
│   └── table_structure.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ETL Workflow

### Extract
- Read sales data from an Excel file (`sales_data.xlsx`) using Pandas.

### Transform
- Checked for duplicate records.
- Removed duplicate records.
- Created a new column `Total_Amount` (`Quantity × Price`).
- Verified data types.
- Saved the cleaned data as `cleaned_sales_data.xlsx`.

### Load
- Connected Python to MySQL using SQLAlchemy.
- Loaded the cleaned data into the `sales` table in the `sales_etl` database.
- Verified the loaded data using SQL queries.

## SQL Analysis Performed

The following SQL queries were executed after loading the data into MySQL:

- Display all sales records.
- Count total number of records.
- Calculate customer-wise total spending.
- Calculate category-wise sales.
- Find top-selling products.
- Analyze sales by date.
- Filter Electronics category.
- Display table structure.

## Skills Demonstrated

- Python Programming
- Pandas Data Analysis
- ETL Pipeline Development
- Data Cleaning
- MySQL
- SQL Queries
- SQLAlchemy
- Excel Data Processing
- Git & GitHub

## Project Screenshots

### 1. All Sales Records
![All Sales](screenshots/select_all_sales.png)

### 2. Total Records
![Row Count](screenshots/row_count.png)

### 3. Customer Total Spending
![Customer Spending](screenshots/customer_total_spending.png)

### 4. Category Sales
![Category Sales](screenshots/category_sales.png)

### 5. Top Products
![Top Products](screenshots/top_products.png)

### 6. Sales by Date
![Sales by Date](screenshots/sales_by_date.png)

### 7. Electronics Sales
![Electronics Sales](screenshots/electronics_sales.png)

### 8. Table Structure
![Table Structure](screenshots/table_structure.png)

## How to Run

1. Clone the repository.

2. Create a virtual environment.

```bash
py -m venv venv
```

3. Activate the virtual environment.

```bash
venv\Scripts\activate
```

4. Install the required packages.

```bash
pip install -r requirements.txt
```

5. Run the scripts in order.

```bash
cd scripts

py extract.py
py transform.py
py load.py
```

6. Open MySQL Workbench and verify the loaded data.

```sql
USE sales_etl;

SELECT * FROM sales;
```

## Author

**Omprakash Jadhav**

Final Year Computer Engineering Student

Aspiring Data Engineer

