-- d) Heç vaxt satılmamış filmlər (anti-join: LEFT JOIN + IS NULL).
SELECT i.item_id, i.title, i.category, i.price
FROM dim_item i
LEFT JOIN fact_ticket_sales f ON f.item_key = i.item_key
WHERE f.event_id IS NULL
ORDER BY i.item_id;