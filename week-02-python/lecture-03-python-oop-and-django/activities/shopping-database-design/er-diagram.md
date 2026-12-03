# Shopping Management System — ER Diagram

## 1. Entity Relationship Diagram

The following diagram represents the database structure of the Shopping Management System, including its entities, attributes, primary keys, foreign keys, and relationships.

![Shopping System ER Diagram](./er-diagram.png)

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


