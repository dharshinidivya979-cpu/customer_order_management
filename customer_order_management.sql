-- Customer Order and Delivery Management
-- SQLite-compatible setup script

DROP TABLE IF EXISTS customer_orders;

CREATE TABLE customer_orders (
    order_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    city TEXT,
    product_name TEXT,
    quantity INTEGER,
    order_amount REAL,
    discount REAL,
    order_date TEXT,
    delivery_date TEXT,
    referral_code TEXT,
    remarks TEXT
);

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
