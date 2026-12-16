-- c) Filial üzrə aylıq gəlir artımı faizi (LAG).
WITH monthly AS (
    SELECT b.branch_name,
           date_trunc('month', d.full_date) AS month_start,
           SUM(f.amount)                    AS revenue
    FROM fact_ticket_sales f
    JOIN dim_branch b ON b.branch_key = f.branch_key
    JOIN dim_date   d ON d.date_key   = f.date_key
    GROUP BY b.branch_name, date_trunc('month', d.full_date)
)
SELECT branch_name,
       month_start,
       revenue,
       LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month_start) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month_start))
             / NULLIF(LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month_start), 0), 1) AS growth_pct
FROM monthly
ORDER BY branch_name, month_start;