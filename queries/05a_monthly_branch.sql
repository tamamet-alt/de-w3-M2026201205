-- a) Filial üzrə aylıq hadisə sayı və gəlir (CTE ilə). Filial = satışın baş verdiyi filial.
WITH monthly AS (
    SELECT b.branch_name,
           d.year,
           d.month,
           COUNT(*)        AS event_count,
           SUM(f.quantity) AS tickets,
           SUM(f.amount)   AS revenue
    FROM fact_ticket_sales f
    JOIN dim_branch b ON b.branch_key = f.branch_key
    JOIN dim_date   d ON d.date_key   = f.date_key
    GROUP BY b.branch_name, d.year, d.month
)
SELECT *
FROM monthly
ORDER BY branch_name, year, month;