-- ============================================================
-- MINI PROJECT 4: E-Commerce Customer Purchase Analysis
-- SQL Queries File
-- Dataset: purchases.csv
-- ============================================================

-- TABLE SETUP
CREATE TABLE IF NOT EXISTS purchases (
    customer_id   INT,
    customer_name VARCHAR(50),
    city          VARCHAR(50),
    product       VARCHAR(50),
    quantity      INT,
    price         DECIMAL(10,2)
);

INSERT INTO purchases VALUES
(1, 'Arjun', 'Pune',   'Mobile',     1, 20000),
(2, 'Sneha', 'Mumbai', 'Laptop',     1, 60000),
(3, 'Akash', 'Pune',   'Headphones', 2,  2000),
(4, 'Ritu',  'Nagpur', 'Tablet',     1, 25000),
(5, 'Meena', 'Mumbai', 'Mobile',     2, 20000);

-- ============================================================
-- ORIGINAL TASKS (Given)
-- ============================================================

-- SQL Task 1: Display all purchase records
-- Fetches every row and column from the purchases table.
SELECT * FROM purchases;

-- SQL Task 2: Calculate total spending per customer
-- Groups by customer and sums (quantity × price) to get total spend.
SELECT customer_id, customer_name,
       SUM(quantity * price) AS total_spending
FROM purchases
GROUP BY customer_id, customer_name
ORDER BY total_spending DESC;

-- SQL Task 3: Identify the most purchased product (by quantity)
-- Groups by product, sums quantities, returns the one with the highest total.
SELECT product, SUM(quantity) AS total_quantity
FROM purchases
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 1;

-- SQL Task 4: Calculate city-wise revenue
-- Groups by city and sums total purchase values (qty × price) per city.
SELECT city, SUM(quantity * price) AS city_revenue
FROM purchases
GROUP BY city
ORDER BY city_revenue DESC;

-- ============================================================
-- ADDITIONAL TASKS (Added)
-- ============================================================

-- SQL Task 5: Add a computed column showing total purchase value per row
-- Calculates quantity × price inline without altering the table.
SELECT customer_name, product, quantity, price,
       (quantity * price) AS total_purchase_value
FROM purchases;

-- SQL Task 6: Find the highest single purchase value
-- Returns the customer and product for the largest single transaction.
SELECT customer_name, product, city, (quantity * price) AS purchase_value
FROM purchases
ORDER BY purchase_value DESC
LIMIT 1;

-- SQL Task 7: Count the number of purchases per city
-- COUNT(*) with GROUP BY tells how many transactions happened in each city.
SELECT city, COUNT(*) AS number_of_purchases
FROM purchases
GROUP BY city
ORDER BY number_of_purchases DESC;

-- SQL Task 8: Find the average purchase value per product
-- Groups by product and averages the per-row order value.
SELECT product,
       ROUND(AVG(quantity * price), 2) AS avg_purchase_value
FROM purchases
GROUP BY product
ORDER BY avg_purchase_value DESC;

-- SQL Task 9: List customers who spent more than 20,000
-- Computes total spending per customer using HAVING, then filters.
SELECT customer_name, SUM(quantity * price) AS total_spending
FROM purchases
GROUP BY customer_name
HAVING SUM(quantity * price) > 20000;

-- SQL Task 10: Show the top 3 highest-spending customers
-- Ranks customers by total spend and returns the top 3.
SELECT customer_name, SUM(quantity * price) AS total_spending
FROM purchases
GROUP BY customer_name
ORDER BY total_spending DESC
LIMIT 3;

-- SQL Task 11: Find all customers from Mumbai
-- Filters records using WHERE city = 'Mumbai'.
SELECT customer_id, customer_name, product, quantity, price
FROM purchases
WHERE city = 'Mumbai';

-- SQL Task 12: Calculate total revenue across all purchases
-- SUM of all (quantity × price) values gives overall revenue.
SELECT SUM(quantity * price) AS total_revenue
FROM purchases;

-- SQL Task 13: Find distinct products sold
-- DISTINCT removes duplicates so each product appears once.
SELECT DISTINCT product
FROM purchases;

-- SQL Task 14: Show percentage of total revenue contributed by each city
-- Divides city revenue by total revenue and scales to 100%.
SELECT city,
       SUM(quantity * price) AS city_revenue,
       ROUND(SUM(quantity * price) * 100.0 / (SELECT SUM(quantity * price) FROM purchases), 2) AS pct_contribution
FROM purchases
GROUP BY city
ORDER BY pct_contribution DESC;

-- SQL Task 15: Rank customers by total spending using RANK()
-- Window function RANK() assigns 1 to the highest-spending customer.
SELECT customer_name, city,
       SUM(quantity * price) AS total_spending,
       RANK() OVER (ORDER BY SUM(quantity * price) DESC) AS spending_rank
FROM purchases
GROUP BY customer_name, city;

-- SQL Task 16: Find the average quantity purchased per product
-- Groups by product and computes mean quantity across orders.
SELECT product, ROUND(AVG(quantity), 2) AS avg_quantity
FROM purchases
GROUP BY product;

-- SQL Task 17: Show product popularity (total quantity sold across all cities)
-- Groups by product, sums quantity, orders by popularity.
SELECT product, SUM(quantity) AS total_sold
FROM purchases
GROUP BY product
ORDER BY total_sold DESC;

-- SQL Task 18: Calculate city-wise number of unique customers
-- COUNT(DISTINCT customer_id) ensures each customer is counted once per city.
SELECT city, COUNT(DISTINCT customer_id) AS unique_customers
FROM purchases
GROUP BY city;

-- SQL Task 19: Display a full purchase summary with product category insight
-- Shows customer, product, city, and computed purchase value in one view.
SELECT customer_name, city, product, quantity, price,
       (quantity * price) AS total_purchase
FROM purchases
ORDER BY total_purchase DESC;
