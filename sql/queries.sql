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

-- INNER JOIN

SELECT
    c.customer_name,
    o.order_id
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id;

-- LEFT JOIN

SELECT
    c.customer_name,
    o.order_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id;

-- RIGHT JOIN
-- SQLite does not support RIGHT JOIN directly.
-- Demonstration query:

SELECT
    c.customer_name,
    o.order_id
FROM orders o
LEFT JOIN customers c
    ON c.customer_id = o.customer_id;

-- UNION

SELECT customer_name AS name
FROM customers

UNION

SELECT product_name AS name
FROM products;

-- CASE

SELECT
    product_name,
    price,
    CASE
        WHEN price > 1000
            THEN 'Premium'
        WHEN price > 500
            THEN 'Standard'
        ELSE 'Budget'
    END AS category
FROM products;

-- CTE

WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS total_orders
    FROM orders
    GROUP BY customer_id
)

SELECT *
FROM customer_orders;

-- Subquery

SELECT *
FROM products
WHERE price >
(
    SELECT AVG(price)
    FROM products
);

-- ROW_NUMBER

SELECT
    product_name,
    price,
    ROW_NUMBER()
    OVER (
        ORDER BY price DESC
    ) AS row_num
FROM products;

-- RANK

SELECT
    product_name,
    price,
    RANK()
    OVER (
        ORDER BY price DESC
    ) AS rank_num
FROM products;

-- DENSE_RANK

SELECT
    product_name,
    price,
    DENSE_RANK()
    OVER (
        ORDER BY price DESC
    ) AS dense_rank_num
FROM products;

-- LAG

SELECT
    payment_id,
    amount,
    LAG(amount)
    OVER (
        ORDER BY payment_id
    ) AS previous_amount
FROM payments;

-- LEAD

SELECT
    payment_id,
    amount,
    LEAD(amount)
    OVER (
        ORDER BY payment_id
    ) AS next_amount
FROM payments;