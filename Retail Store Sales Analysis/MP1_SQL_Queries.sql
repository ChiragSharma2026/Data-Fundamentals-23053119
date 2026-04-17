-- ============================================================
-- MINI PROJECT 1: Retail Store Sales Analysis
-- SQL Queries File
-- Dataset: sales_data.csv
-- ============================================================

-- TABLE SETUP (Run this first to create and populate the table)
CREATE TABLE IF NOT EXISTS sales_data (
    order_id    INT PRIMARY KEY,
    order_date  DATE,
    city        VARCHAR(50),
    product     VARCHAR(50),
    category    VARCHAR(50),
    quantity    INT,
    price       DECIMAL(10,2)
);

INSERT INTO sales_data VALUES
(1001, '2025-01-10', 'Pune',   'Laptop',     'Electronics', 2, 50000),
(1002, '2025-01-11', 'Mumbai', 'Mobile',     'Electronics', 3, 20000),
(1003, '2025-01-11', 'Pune',   'Headphones', 'Accessories', 5,  2000),
(1004, '2025-01-12', 'Nagpur', 'Keyboard',   'Accessories', 4,  1500),
(1005, '2025-01-13', 'Mumbai', 'Laptop',     'Electronics', 1, 50000);

-- ============================================================
-- ORIGINAL TASKS (Given)
-- ============================================================

-- SQL Task 1: Display all sales records
-- Retrieves every row and column from the sales_data table.
SELECT * FROM sales_data;

-- SQL Task 2: Calculate total sales revenue
-- Multiplies quantity × price for each order and sums everything.
SELECT SUM(quantity * price) AS total_revenue
FROM sales_data;

-- SQL Task 3: Identify the top-selling product by quantity
-- Groups by product, sums quantities, orders highest first, shows only top 1.
SELECT product, SUM(quantity) AS total_quantity_sold
FROM sales_data
GROUP BY product
ORDER BY total_quantity_sold DESC
LIMIT 1;

-- SQL Task 4: Calculate total revenue generated in each city
-- Groups orders by city and computes revenue (qty × price) per city.
SELECT city, SUM(quantity * price) AS city_revenue
FROM sales_data
GROUP BY city
ORDER BY city_revenue DESC;

-- SQL Task 5: Calculate category-wise revenue
-- Groups by product category and computes total revenue per category.
SELECT category, SUM(quantity * price) AS category_revenue
FROM sales_data
GROUP BY category
ORDER BY category_revenue DESC;

-- SQL Task 6: Identify the highest-value order
-- Computes order value for each row, returns the single highest one.
SELECT order_id, product, city, (quantity * price) AS order_value
FROM sales_data
ORDER BY order_value DESC
LIMIT 1;

-- SQL Task 7: Calculate the average product price
-- Averages the price column across all records.
SELECT AVG(price) AS average_price
FROM sales_data;

-- ============================================================
-- ADDITIONAL TASKS (Added)
-- ============================================================

-- SQL Task 8: Count the total number of orders placed
-- Uses COUNT(*) to return the total number of rows i.e. orders.
SELECT COUNT(*) AS total_orders
FROM sales_data;

-- SQL Task 9: List all distinct cities where sales occurred
-- DISTINCT removes duplicates so each city appears only once.
SELECT DISTINCT city
FROM sales_data;

-- SQL Task 10: Find all orders where the order value exceeds 50,000
-- Filters rows using a WHERE clause on the computed order value.
SELECT order_id, product, city, quantity, price, (quantity * price) AS order_value
FROM sales_data
WHERE (quantity * price) > 50000;

-- SQL Task 11: Calculate total quantity sold per product
-- Groups by product and sums quantities to show demand per product.
SELECT product, SUM(quantity) AS total_quantity
FROM sales_data
GROUP BY product
ORDER BY total_quantity DESC;

-- SQL Task 12: Find the cheapest and most expensive product
-- Returns the minimum and maximum price values from the table.
SELECT 
    MIN(price) AS cheapest_product_price,
    MAX(price) AS most_expensive_product_price
FROM sales_data;

-- SQL Task 13: List all sales from a specific city (Pune)
-- Filters records using WHERE to show only Pune orders.
SELECT * FROM sales_data
WHERE city = 'Pune';

-- SQL Task 14: Calculate the number of orders and total revenue per category
-- Combines COUNT and SUM in one GROUP BY query for category-level summary.
SELECT 
    category,
    COUNT(order_id)          AS number_of_orders,
    SUM(quantity * price)    AS total_revenue
FROM sales_data
GROUP BY category;

-- SQL Task 15: Rank products by total revenue using a subquery
-- Creates a derived table with revenue per product, then orders it.
SELECT product, total_revenue,
       RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank
FROM (
    SELECT product, SUM(quantity * price) AS total_revenue
    FROM sales_data
    GROUP BY product
) AS product_revenue;

-- SQL Task 16: Find orders placed in January 2025
-- Uses BETWEEN on dates to filter for a specific month.
SELECT * FROM sales_data
WHERE order_date BETWEEN '2025-01-01' AND '2025-01-31';

-- SQL Task 17: Calculate the percentage contribution of each city to total revenue
-- Divides city revenue by total revenue and multiplies by 100 for percentage.
SELECT 
    city,
    SUM(quantity * price) AS city_revenue,
    ROUND(SUM(quantity * price) * 100.0 / (SELECT SUM(quantity * price) FROM sales_data), 2) AS revenue_percentage
FROM sales_data
GROUP BY city
ORDER BY revenue_percentage DESC;

-- SQL Task 18: Find products sold in more than one city
-- Groups by product, counts distinct cities, filters those appearing in 2+ cities.
SELECT product, COUNT(DISTINCT city) AS cities_sold_in
FROM sales_data
GROUP BY product
HAVING COUNT(DISTINCT city) > 1;

-- SQL Task 19: Display orders sorted by order date (ascending)
-- ORDER BY on the date column sorts chronologically.
SELECT * FROM sales_data
ORDER BY order_date ASC;
