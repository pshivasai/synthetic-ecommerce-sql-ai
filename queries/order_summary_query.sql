WITH order_item_stats AS (
    SELECT 
        oi.order_id,
        SUM(oi.quantity) AS item_count,
        COUNT(DISTINCT oi.product_id) AS distinct_products
    FROM order_items oi
    GROUP BY oi.order_id
),
top_products AS (
    SELECT 
        oi.order_id,
        p.name AS top_product_name,
        ROW_NUMBER() OVER (PARTITION BY oi.order_id ORDER BY oi.quantity DESC, p.name ASC) AS rn
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
),
top_product_per_order AS (
    SELECT 
        order_id,
        top_product_name
    FROM top_products
    WHERE rn = 1
),
order_product_ratings AS (
    SELECT 
        oi.order_id,
        AVG(r.rating) AS avg_product_rating
    FROM order_items oi
    JOIN reviews r ON oi.product_id = r.product_id
    GROUP BY oi.order_id
)
SELECT 
    o.order_id,
    o.order_date,
    o.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.email AS customer_email,
    o.total_amount,
    COALESCE(ois.item_count, 0) AS item_count,
    COALESCE(ois.distinct_products, 0) AS distinct_products,
    tpo.top_product_name,
    opr.avg_product_rating
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
LEFT JOIN order_item_stats ois ON o.order_id = ois.order_id
LEFT JOIN top_product_per_order tpo ON o.order_id = tpo.order_id
LEFT JOIN order_product_ratings opr ON o.order_id = opr.order_id
ORDER BY o.order_id;

