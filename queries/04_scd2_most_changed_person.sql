-- Ən çox versiyası olan tamaşaçının bütün versiyaları (SCD 2)
SELECT person_key, person_id, name, branch, plan, valid_from, valid_to, is_current
FROM dim_person
WHERE person_id = (
    SELECT person_id
    FROM dim_person
    GROUP BY person_id
    ORDER BY COUNT(*) DESC, person_id
    LIMIT 1
)
ORDER BY valid_from;