-- Week 03 - Day 2
-- SQL practice: SELECT, WHERE, UPDATE and DELETE
-- This script creates its own practice database and table.

CREATE DATABASE IF NOT EXISTS web_engineering_practice;
USE web_engineering_practice;

CREATE TABLE IF NOT EXISTS employees (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    employee_name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL
);

-- Sample records
INSERT INTO employees (employee_name, department, salary)
VALUES
    ('Ali', 'IT', 65000.00),
    ('Sara', 'HR', 55000.00),
    ('Ahmed', 'IT', 72000.00),
    ('Ayesha', 'Finance', 60000.00);

-- SELECT: retrieve all records
SELECT * FROM employees;

-- SELECT specific columns
SELECT employee_name, department
FROM employees;

-- WHERE: filter records
SELECT *
FROM employees
WHERE department = 'IT';

-- UPDATE: change a record
UPDATE employees
SET salary = 68000.00
WHERE employee_id = 1;

-- Verify the update
SELECT *
FROM employees
WHERE employee_id = 1;

-- DELETE: remove a selected record
-- The WHERE condition is important to avoid deleting every row.
DELETE FROM employees
WHERE employee_id = 4;

-- Verify remaining records
SELECT * FROM employees;
