
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    CATEGORIES ||--o{ PRODUCTS : contains
    ORDERS ||--o{ ORDER_ITEMS : includes
    PRODUCTS ||--o{ ORDER_ITEMS : appears_in

    CUSTOMERS {
        int customer_id PK
        varchar name
        varchar email
        varchar phone
    }

    CATEGORIES {
        int category_id PK
        varchar category_name
    }

    PRODUCTS {
        int product_id PK
        varchar product_name
        decimal price
        int category_id FK
    }

    ORDERS {
        int order_id PK
        int customer_id FK
        date order_date
        decimal total_amount
    }

    ORDER_ITEMS {
        int item_id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal unit_price
    }
