CREATE VIEW customer_order_summary AS
SELECT
c.customer_name,
o.order_id,
p.amount
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id
INNER JOIN payments p
ON o.order_id = p.order_id;
