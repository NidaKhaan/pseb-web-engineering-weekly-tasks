
# Shopping Management System — ER Diagram

## 1. Database Relationship Diagram

The following diagram illustrates the entities and their relationships.

```text
+-------------------+
|     CUSTOMERS     |
+-------------------+
| PK customer_id    |
|    name           |
|    email          |
|    phone          |
+-------------------+
         |
         | 1
         |
         | N
+-------------------+
|      ORDERS       |
+-------------------+
| PK order_id       |
| FK customer_id   |
|    order_date     |
|    total_amount   |
+-------------------+
         |
         | 1
         |
         | N
+-------------------+
|    ORDER_ITEMS    |
+-------------------+
| PK item_id        |
| FK order_id       |
| FK product_id     |
|    quantity       |
|    unit_price     |
+-------------------+
         |
         | N
         |
         | 1
+-------------------+
|     PRODUCTS      |
+-------------------+
| PK product_id     |
|    product_name   |
|    price          |
| FK category_id    |
+-------------------+
         |
         | N
         |
         | 1
+-------------------+
|    CATEGORIES     |
+-------------------+
| PK category_id    |
|    category_name  |
+-------------------+

```

## 2. Entities

| Entity | Description |
|---|---|
| Customers | Stores customer information |
| Orders | Stores customer orders |
| Order_Items | Stores products included in orders |
| Products | Stores product information |
| Categories | Stores product categories |

## 3. Relationships

1. One customer can place multiple orders.
2. One order can contain multiple order items.
3. One product can appear in multiple order items.
4. One category can contain multiple products.

## 4. Database Keys

- PK = Primary Key: Uniquely identifies a record.
- FK = Foreign Key: Connects related tables.

## 5. Database Information

- Database: shopping_system
- DBMS: MySQL
- Tool: Navicat
- Database Type: Relational Database
