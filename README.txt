1: Create Database

CREATE DATABASE customer_order_management;

USE customer_order_management;

Step 2: Create Table

CREATE TABLE customer_orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    product_name VARCHAR(100),
    quantity INT,
    order_amount DECIMAL(10,2),
    discount DECIMAL(5,2),
    order_date DATETIME,
    delivery_date DATE,
    referral_code VARCHAR(20),
    remarks VARCHAR(100)
);

Step 3: Insert Sample Data

INSERT INTO customer_orders VALUES
(101, '  Arun Kumar  ', 'ARUN@GMAIL.COM', 'Chennai', 'Laptop', 2, 55000.75, 1500, '2026-01-05 10:30:00', '2026-01-10', 'NEW10', 'Delivered'),

(102, 'Priya Sharma', 'priya@gmail.com', 'Madurai', 'Mobile', 1, 25000.50, 500, '2026-01-08 11:45:00', '2026-01-12', NULL, 'Delivered'),

(103, 'Rahul Raj', 'RAHUL@GMAIL.COM', 'Coimbatore', 'Headphones', 3, 4500.80, 0, '2026-02-10 09:15:00', '2026-02-15', 'SAVE20', NULL),

(104, 'Divya Devi', 'divya@gmail.com', 'Chennai', 'Keyboard', 2, 1800.60, 100, '2026-02-15 14:20:00', NULL, NULL, 'Processing'),

(105, 'Karthik M', 'KARTHIK@GMAIL.COM', 'Trichy', 'Monitor', 1, 12000.90, 1000, '2026-03-01 12:00:00', '2026-03-06', 'NEW10', 'Delivered'),

(106, 'Sneha R', 'sneha@gmail.com', 'Madurai', 'Mouse', 4, 1200.45, 0, '2026-03-05 15:30:00', NULL, 'SAVE20', 'Pending'),

(107, 'Vijay Kumar', 'VIJAY@GMAIL.COM', 'Salem', 'Printer', 1, 8500.75, 500, '2026-03-10 10:00:00', '2026-03-14', NULL, 'Delivered'),

(108, 'Anitha S', 'anitha@gmail.com', 'Chennai', 'Tablet', 2, 30000.50, 2000, '2026-04-02 16:45:00', '2026-04-08', 'NEW10', NULL),

(109, 'Manoj Kumar', 'MANOJ@GMAIL.COM', 'Coimbatore', 'Speaker', 3, 6500.25, 300, '2026-04-10 13:15:00', NULL, NULL, 'Processing'),

(110, 'Keerthana P', 'keerthana@gmail.com', 'Trichy', 'Smart Watch', 1, 7500.80, 500, '2026-05-01 09:30:00', '2026-05-05', 'SAVE20', 'Delivered');

Step 4: SQL Queries for All Topics

1. String Functions
1. CONCAT() – Combine customer name and city.
SELECT CONCAT(customer_name, ' - ', city) AS customer_details
FROM customer_orders;

2. UPPER() – Convert customer names into uppercase.

SELECT UPPER(customer_name) AS uppercase_name
FROM customer_orders;

3. LOWER() – Convert email into lowercase.

SELECT LOWER(email) AS lowercase_email
FROM customer_orders;

4. LENGTH() – Find the length of customer names.

SELECT customer_name, LENGTH(customer_name) AS name_length
FROM customer_orders;

5. SUBSTRING() – Extract the first five characters of customer names.

SELECT customer_name, SUBSTRING(customer_name, 1, 5) AS short_name
FROM customer_orders;

6. TRIM() – Remove unwanted spaces from customer names.

SELECT TRIM(customer_name) AS cleaned_name
FROM customer_orders;

7. REPLACE() – Replace Chennai with Madurai in the displayed city name.

SELECT customer_name,
REPLACE(city, 'Chennai', 'Madurai') AS updated_city
FROM customer_orders;

2. Numeric Functions

1. ROUND() – Round the order amount to the nearest whole number.

SELECT order_amount, ROUND(order_amount) AS rounded_amount
FROM customer_orders;

2. CEIL() – Round the amount up to the next integer.

SELECT order_amount, CEIL(order_amount) AS ceiling_amount
FROM customer_orders;

3. FLOOR() – Round the amount down to the previous integer.

SELECT order_amount, FLOOR(order_amount) AS floor_amount
FROM customer_orders;

4. ABS() – Return the absolute value.

SELECT ABS(-500) AS absolute_value;

5. MOD() – Find the remainder when order ID is divided by 2.

SELECT order_id, MOD(order_id, 2) AS remainder
FROM customer_orders;

3. Date and Time Functions

1. CURRENT_DATE – Display today's date.

SELECT CURRENT_DATE AS today_date;

2. NOW() – Display the current date and time.

SELECT NOW() AS current_datetime;

3. DATE() – Extract only the date from order_date.

SELECT order_id, DATE(order_date) AS order_day
FROM customer_orders;

4. DATEDIFF() – Calculate the number of days between order and delivery dates.

SELECT order_id,
DATEDIFF(delivery_date, DATE(order_date)) AS delivery_days
FROM customer_orders
WHERE delivery_date IS NOT NULL;

5. DATE_ADD() – Calculate the expected delivery date after 7 days.

SELECT order_id, order_date,
DATE_ADD(order_date, INTERVAL 7 DAY) AS expected_delivery
FROM customer_orders;

6. EXTRACT() – Extract the month from the order date.

SELECT order_id,
EXTRACT(MONTH FROM order_date) AS order_month
FROM customer_orders;

4. Conversion Functions

1. CAST() – Convert order amount into an integer.

SELECT order_amount,
CAST(order_amount AS UNSIGNED) AS converted_amount
FROM customer_orders;

2. CONVERT() – Convert order amount into character data.

SELECT order_amount,
CONVERT(order_amount, CHAR) AS amount_text
FROM customer_orders;

5. NULL-Handling Functions

1. COALESCE() – Display a default value when referral code is NULL.

SELECT customer_name,
COALESCE(referral_code, 'No Referral') AS referral_status
FROM customer_orders;

2. NULLIF() – Return NULL when discount is zero.

SELECT customer_name,
NULLIF(discount, 0) AS discount_value
FROM customer_orders;

3. IFNULL() – Display a default message when delivery date is NULL.

SELECT customer_name,
IFNULL(CAST(delivery_date AS CHAR), 'Not Delivered') AS delivery_status
FROM customer_orders;

