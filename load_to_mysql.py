import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="valar",  # replace with your MySQL password
    database="sales_db"
)

cursor = conn.cursor()

# Read CSV file
df = pd.read_csv("sales_data.csv")

# Insert each row into MySQL
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO sales_data 
        (Transaction_ID, Date, Product, Category, Region, 
         Salesperson, Quantity, Unit_Price, Total_Revenue)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, tuple(row))

conn.commit()
print(f"✅ {len(df)} rows inserted into MySQL successfully!")
cursor.close()
conn.close()