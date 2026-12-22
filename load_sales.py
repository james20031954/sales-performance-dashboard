import csv
from getpass import getpass
from pathlib import Path
import mysql.connector

conn = mysql.connector.connect(
    host="localhost", user="root",
    password=getpass("MySQL password: "),
)
cur = conn.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS sales_analytics")
cur.execute("USE sales_analytics")
cur.execute("DROP TABLE IF EXISTS sales")
cur.execute("""
    CREATE TABLE sales (
        order_id INT PRIMARY KEY,
        order_date DATE,
        region VARCHAR(30),
        category VARCHAR(30),
        channel VARCHAR(30),
        sales_rep VARCHAR(30),
        quantity INT,
        unit_price INT,
        discount DECIMAL(4,2),
        returned TINYINT
    )
""")

with open(Path.home() / "sales_project" / "sales.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)  # skip the header row
    rows = list(reader)

cur.executemany("INSERT INTO sales VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", rows)
conn.commit()

cur.execute("SELECT COUNT(*) FROM sales")
print("Rows loaded:", cur.fetchone()[0])
conn.close()