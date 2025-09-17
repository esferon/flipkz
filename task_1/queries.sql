SELECT name,
       email
FROM users
ORDER BY name;


SELECT o.id                        AS order_id,
       u.name                      AS user_name,
       sum(oi.quantity * oi.price) AS order_total
FROM orders o
         INNER JOIN users u ON o.user_id = u.id
         INNER JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, u.name
ORDER BY o.id;


SELECT u.id        AS user_id,
       u.name      AS user_name,
       count(o.id) AS order_count
FROM users u
         LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name
ORDER BY order_count DESC;


SELECT category,
       AVG(price) AS avg_price,
       MIN(price) AS min_price,
       MAX(price) AS max_price
FROM products
GROUP BY category
ORDER BY category;


SELECT u.id        AS user_id,
       u.name      AS user_name,
       COUNT(o.id) AS order_count
FROM users u
         LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name
ORDER BY order_count DESC;


SELECT o.id                          AS order_id,
       COUNT(DISTINCT oi.product_id) AS distinct_products_count,
       SUM(oi.quantity * oi.price)   AS order_total
FROM orders o
         JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id
ORDER BY o.id;


SELECT DISTINCT o.id AS order_id,
                o.user_id,
                o.order_date
FROM orders o
         JOIN order_items oi ON o.id = oi.order_id
         JOIN products p ON oi.product_id = p.id
WHERE p.category = 'Electronics'
ORDER BY o.id;


SELECT u.id                        AS user_id,
       u.name                      AS user_name,
       SUM(oi.quantity * oi.price) AS total_spent
FROM users u
         JOIN orders o ON u.id = o.user_id
         JOIN order_items oi ON o.id = oi.order_id
GROUP BY u.id, u.name
HAVING SUM(oi.quantity * oi.price) > 10000
ORDER BY total_spent DESC;