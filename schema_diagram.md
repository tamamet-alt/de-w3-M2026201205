# Ulduz sxemi (Mermaid)

```mermaid
erDiagram
    dim_date ||--o{ fact_ticket_sales : date_key
    dim_person ||--o{ fact_ticket_sales : person_key
    dim_item ||--o{ fact_ticket_sales : item_key
    dim_branch ||--o{ fact_ticket_sales : branch_key
    fact_ticket_sales {
        int event_id PK
        int date_key FK
        int person_key FK
        int item_key FK
        int branch_key FK
        int quantity
        decimal unit_price
        decimal amount
    }
    dim_date {
        int date_key PK
        date full_date
        int year
        int month
    }
    dim_person {
        int person_key PK
        int person_id
        string name
        string branch
        string plan
        date valid_from
        date valid_to
        bool is_current
    }
    dim_item {
        int item_key PK
        int item_id
        string title
        string category
        decimal price
    }
    dim_branch {
        int branch_key PK
        string branch_name
    }
```
