-- SELECT

SELECT *
FROM customers;

-- WHERE

SELECT *
FROM products
WHERE price > 500;

-- GROUP BY

SELECT
customer_id,
COUNT(*) AS total_orders
FROM orders
GROUP BY customer_id;

-- ORDER BY

SELECT *
FROM products
ORDER BY price DESC;
