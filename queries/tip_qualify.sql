-- 5b-nin QUALIFY versiyası: top-3 film, ranked CTE-siz
WITH monthly_item AS (
    SELECT d.year, d.month, i.title, SUM(f.amount) AS revenue
    FROM fact_ticket_sales f
    JOIN dim_item i ON i.item_key = f.item_key
    JOIN dim_date d ON d.date_key = f.date_key
    GROUP BY d.year, d.month, i.title
)
SELECT year, month, DENSE_RANK() OVER (PARTITION BY year, month ORDER BY revenue DESC) AS rnk, title, revenue
FROM monthly_item
QUALIFY rnk <= 3
ORDER BY year, month, rnk;
