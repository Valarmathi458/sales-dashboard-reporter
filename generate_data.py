import csv
import random
from datetime import date, timedelta

random.seed(42)

products = ["Laptop", "Mobile Phone", "Headphones", "Tablet", "Smartwatch", "Keyboard", "Monitor", "Mouse"]
regions = ["North", "South", "East", "West"]
salespersons = ["Ananya", "Ravi", "Priya", "Karthik", "Meena", "Suresh", "Divya", "Arjun"]
categories = {
    "Laptop": "Electronics", "Mobile Phone": "Electronics", "Tablet": "Electronics",
    "Headphones": "Accessories", "Smartwatch": "Accessories", "Keyboard": "Accessories",
    "Monitor": "Peripherals", "Mouse": "Peripherals"
}
base_prices = {
    "Laptop": 55000, "Mobile Phone": 22000, "Headphones": 4500, "Tablet": 30000,
    "Smartwatch": 12000, "Keyboard": 2500, "Monitor": 18000, "Mouse": 900
}

rows = []
start = date(2024, 1, 1)
for i in range(1000):
    d = start + timedelta(days=random.randint(0, 364))
    product = random.choice(products)
    qty = random.randint(1, 10)
    price = base_prices[product] + random.randint(-2000, 2000)
    rows.append([
        f"TXN{1000+i}",
        d.strftime("%Y-%m-%d"),
        product,
        categories[product],
        random.choice(regions),
        random.choice(salespersons),
        qty,
        round(price, 2),
        round(qty * price, 2)
    ])

with open("sales_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Transaction_ID","Date","Product","Category","Region","Salesperson","Quantity","Unit_Price","Total_Revenue"])
    writer.writerows(rows)
print("sales_data.csv created with 1000 rows.")
