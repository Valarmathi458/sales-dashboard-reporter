# 📊 Sales Dashboard Reporter

**Author:** Valarmathi M  
**Tech Stack:** Python · pandas · SQLAlchemy · MySQL · openpyxl  
**Purpose:** Automates sales reporting by connecting to a MySQL database and generating a formatted, multi-sheet Excel dashboard.

---

## What It Does

Connects to a MySQL database, processes 1000+ sales transactions, and generates a professional Excel report with 6 sheets:

| Sheet | Contents |
|---|---|
| 📊 Summary | KPI cards — Total Revenue, Orders, Units Sold, Top Performers |
| 📅 Monthly Trend | Month-by-month revenue with auto-calculated growth % |
| 📦 By Product | Revenue, orders, units per product |
| 🌍 By Region | Regional breakdown with revenue share % |
| 👤 By Salesperson | Individual performance ranking |
| 📋 Raw Data | Cleaned, formatted source data |

---

## Project Structure

    sales_dashboard/
    ├── sales_dashboard.py   ← Main script (MySQL → Excel)
    ├── generate_data.py     ← Generates 1000 sample transactions
    ├── load_to_mysql.py     ← Loads CSV data into MySQL
    ├── sales_data.csv       ← Sample input data
    ├── sales_report.xlsx    ← Generated output (after running)
    └── README.md

---

## How to Run

### 1. Install dependencies

    pip install pandas openpyxl sqlalchemy mysql-connector-python

### 2. Set up MySQL database

Run this in MySQL Workbench:

    CREATE DATABASE IF NOT EXISTS sales_db;
    USE sales_db;

    CREATE TABLE IF NOT EXISTS sales_data (
        Transaction_ID VARCHAR(20),
        Date           DATE,
        Product        VARCHAR(50),
        Category       VARCHAR(50),
        Region         VARCHAR(20),
        Salesperson    VARCHAR(50),
        Quantity       INT,
        Unit_Price     DECIMAL(10,2),
        Total_Revenue  DECIMAL(10,2)
    );

### 3. Generate and load sample data

    python generate_data.py
    python load_to_mysql.py

### 4. Run the dashboard

    python sales_dashboard.py

---

## Database Connection

Update the connection string in sales_dashboard.py:

    engine = create_engine("mysql+mysqlconnector://root:your_password@localhost/sales_db")

---

## Sample Output

    Loading data from MySQL database...
    Loaded 1,000 records across 12 months.
    Building Excel report...
    Report saved to sales_report.xlsx

    Key Metrics
       Total Revenue    :    92,032,790
       Total Orders     :         1,000
       Units Sold       :         5,471
       Avg Order Value  :        92,033
       Top Product      :        Laptop
       Top Region       :          East
       Top Salesperson  :         Divya

---

## Skills Demonstrated

- **Python (pandas)** — data loading from MySQL, cleaning, groupby aggregations, date parsing
- **MySQL** — database creation, table design, data storage and querying
- **SQLAlchemy** — production-grade Python to MySQL connection
- **openpyxl** — multi-sheet Excel generation with formatting and Excel formulas
- **Data Analysis** — KPI computation, trend analysis, performance ranking
- **Business Reporting** — automated dashboard for management decision-making

---

## Possible Extensions

- Schedule as a cron job for automated weekly reports
- Add Power BI connection to visualise the MySQL data
- Add email automation to send report every Monday morning
- Connect to live transaction data from an ERP system