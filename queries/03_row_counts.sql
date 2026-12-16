-- Hər cədvəldəki sətir sayı
SELECT 'dim_date' AS table_name, COUNT(*) AS row_count FROM dim_date
UNION ALL SELECT 'dim_branch', COUNT(*) FROM dim_branch
UNION ALL SELECT 'dim_item', COUNT(*) FROM dim_item
UNION ALL SELECT 'dim_person', COUNT(*) FROM dim_person
UNION ALL SELECT 'fact_ticket_sales', COUNT(*) FROM fact_ticket_sales;
