
# Shopping Management System — ER Diagram

## 1. Entity Relationship Diagram

The following diagram represents the database structure of the Shopping Management System, including its entities, attributes, primary keys, foreign keys, and relationships.

```mermaid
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
```

## 2. Entities Description

| Entity | Description |
|---|---|
| Customers | Stores customer details. |
| Categories | Stores product categories. |
| Products | Stores available products. |
| Orders | Stores customer orders. |
| Order_Items | Stores products included in each order. |

## 3. Relationships

1. Customers → Orders: One customer can place multiple orders.
2. Categories → Products: One category can contain multiple products.
3. Orders → Order_Items: One order can contain multiple items.
4. Products → Order_Items: One product can appear in multiple order items.

## 4. Database Keys

- **Primary Key (PK):** Uniquely identifies each record.
- **Foreign Key (FK):** Connects one table to another table.

## 5. Database Design Summary

The Shopping Management System uses a relational database structure. The Order_Items table connects Orders and Products, resolving their many-to-many relationship.

**Database:** shopping_system  
**Tool:** Navicat  
**DBMS:** MySQL
