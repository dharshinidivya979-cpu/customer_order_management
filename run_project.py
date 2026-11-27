from pathlib import Path
import sqlite3
from datetime import datetime

project_dir = Path(__file__).resolve().parent
database_path = project_dir / "customer_order_management.db"

connection = sqlite3.connect(database_path)
connection.row_factory = sqlite3.Row
setup_sql = (project_dir / "customer_order_management.sql").read_text(encoding="utf-8")
connection.executescript(setup_sql)

def run(title, sql, parameters=(), limit=10):
    print(f"\n{title}")
    print("-" * 90)
    rows = connection.execute(sql, parameters).fetchall()
    if rows:
        print(" | ".join(rows[0].keys()))
        for row in rows[:limit]:
            print(" | ".join("NULL" if value is None else str(value) for value in row))
        if len(rows) > limit:
            print(f"... {len(rows) - limit} more rows")
    print(f"Rows: {len(rows)}")

run("CONCAT - Customer and City", "SELECT customer_name || ' - ' || city AS customer_details FROM customer_orders")
run("UPPER - Customer Names", "SELECT UPPER(customer_name) AS uppercase_name FROM customer_orders")
run("LOWER - Email Addresses", "SELECT LOWER(email) AS lowercase_email FROM customer_orders")
run("LENGTH - Customer Name Length", "SELECT customer_name, LENGTH(customer_name) AS name_length FROM customer_orders")
run("SUBSTRING - First Five Characters", "SELECT customer_name, SUBSTR(customer_name, 1, 5) AS short_name FROM customer_orders")
run("TRIM - Remove Unwanted Spaces", "SELECT TRIM(customer_name) AS cleaned_name FROM customer_orders")
run("REPLACE - Chennai with Madurai", "SELECT customer_name, REPLACE(city, 'Chennai', 'Madurai') AS updated_city FROM customer_orders")
run("Numeric - ROUND, CEIL, FLOOR", "SELECT order_amount, ROUND(order_amount) AS rounded_amount, CEIL(order_amount) AS ceiling_amount, FLOOR(order_amount) AS floor_amount FROM customer_orders")
run("Numeric - Absolute Value", "SELECT ABS(-500) AS absolute_value")
run("Numeric - MOD", "SELECT order_id, order_id % 2 AS remainder FROM customer_orders")

print("\nCURRENT DATE and NOW")
print("-" * 90)
print("today_date |", datetime.now().strftime("%Y-%m-%d"))
print("current_datetime |", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

run("DATE - Order Date", "SELECT order_id, DATE(order_date) AS order_day FROM customer_orders")
run("DATEDIFF - Delivery Days", "SELECT order_id, CAST(julianday(delivery_date) - julianday(DATE(order_date)) AS INTEGER) AS delivery_days FROM customer_orders WHERE delivery_date IS NOT NULL")
run("DATE_ADD - 7 Days After Order", "SELECT order_id, order_date, DATE(order_date, '+7 days') AS expected_delivery FROM customer_orders")
run("EXTRACT Month", "SELECT order_id, CAST(STRFTIME('%m', order_date) AS INTEGER) AS order_month FROM customer_orders")
run("CAST - Order Amount to Integer", "SELECT order_amount, CAST(order_amount AS INTEGER) AS converted_amount FROM customer_orders")
run("CONVERT - Amount as Text", "SELECT order_amount, CAST(order_amount AS TEXT) AS amount_text FROM customer_orders")
run("COALESCE - Referral Code", "SELECT customer_name, COALESCE(referral_code, 'No Referral') AS referral_status FROM customer_orders")
run("NULLIF - Zero Discount", "SELECT customer_name, NULLIF(discount, 0) AS discount_value FROM customer_orders")
run("IFNULL - Delivery Date", "SELECT customer_name, IFNULL(delivery_date, 'Not Delivered') AS delivery_status FROM customer_orders")

print("\nDatabase:", database_path)
connection.close()
