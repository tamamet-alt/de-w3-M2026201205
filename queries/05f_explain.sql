EXPLAIN ANALYZE
-- b) Hər ayın top-3 filmi (gəlirə görə). DENSE_RANK seçilib: iki film bərabər gəlir gətirsə, ikisi də eyni yeri tutur və sonrakı yer itmir.
WITH monthly_item AS (
    SELECT d.year,
           d.month,
           i.title,
           SUM(f.amount) AS revenue
    FROM fact_ticket_sales f
    JOIN dim_item i ON i.item_key = f.item_key
    JOIN dim_date d ON d.date_key = f.date_key
    GROUP BY d.year, d.month, i.title
),
ranked AS (
    SELECT *,
           DENSE_RANK() OVER (PARTITION BY year, month ORDER BY revenue DESC) AS rnk
    FROM monthly_item
)
SELECT year, month, rnk, title, revenue
FROM ranked
WHERE rnk <= 3
ORDER BY year, month, rnk;