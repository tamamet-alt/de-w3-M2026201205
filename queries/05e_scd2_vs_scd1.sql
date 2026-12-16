-- e) Tamaşaçının filialı üzrə gəlir: SCD 2 (satış anındakı filial) və SCD 1 (cari filial).
WITH scd2 AS (          -- satışın bağlı olduğu versiyanın filialı
    SELECT p.branch AS branch_name, SUM(f.amount) AS revenue_scd2
    FROM fact_ticket_sales f
    JOIN dim_person p ON p.person_key = f.person_key
    GROUP BY p.branch
),
scd1 AS (               -- hər tamaşaçının CARİ filialı (köhnə satışlar da ora düşür)
    SELECT cur.branch AS branch_name, SUM(f.amount) AS revenue_scd1
    FROM fact_ticket_sales f
    JOIN dim_person p   ON p.person_key = f.person_key
    JOIN dim_person cur ON cur.person_id = p.person_id AND cur.is_current
    GROUP BY cur.branch
)
SELECT COALESCE(a.branch_name, b.branch_name) AS branch_name,
       a.revenue_scd2,
       b.revenue_scd1,
       ROUND(b.revenue_scd1 - a.revenue_scd2, 2) AS difference,
       ROUND(100.0 * (b.revenue_scd1 - a.revenue_scd2) / a.revenue_scd2, 2) AS difference_pct
FROM scd2 a
FULL JOIN scd1 b ON b.branch_name = a.branch_name
ORDER BY branch_name;