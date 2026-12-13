# SQL Essentials for Data Science

A beginner-friendly, hands-on SQL practice project covering the core SQL skills used in data analysis and data science. The exercises use a small sales database and Python's built-in SQLite support, so you can practise SQL directly inside Jupyter Notebook without setting up a separate database server.

## About this project

SQL (Structured Query Language) is used to retrieve, filter, summarise and combine data stored in relational databases. Python is widely used for data cleaning, exploratory data analysis, visualisation and machine learning. Learning both helps build a practical data workflow: use SQL to obtain the data you need, then use Python tools such as Pandas to continue the analysis.

This project focuses on four essential SQL building blocks:

- **SELECT** - retrieve the columns and records needed for an analysis.
- **WHERE** - filter records using conditions.
- **GROUP BY** - summarise records by categories or groups.
- **JOIN** - combine related information stored in multiple tables.

It also introduces aggregate functions, sorting, distinct values, limiting results and filtering grouped results with `HAVING`.

## Learning objectives

After completing the notebook, you should be able to:

1. Explain what a relational database and a table are.
2. Read data from a table using `SELECT`.
3. Filter records with comparison operators, `AND`, `OR` and `BETWEEN`.
4. Sort results using `ORDER BY` and limit output using `LIMIT`.
5. Use `COUNT()`, `SUM()`, `AVG()`, `MIN()` and `MAX()`.
6. Group records with `GROUP BY` and filter groups with `HAVING`.
7. Explain the difference between `INNER JOIN` and `LEFT JOIN`.
8. Write queries that combine customer, product and order information.
9. Load SQL query results into a Pandas DataFrame.
10. Describe how SQL and Python complement one another in a data science workflow.

## Project structure

```text
SQL-Essentials-for-Data-Science/
│
├── SQL_Essentials_for_Data_Science.ipynb
└── README.md
```

## Tools and libraries

| Tool | Purpose |
|---|---|
| Python 3 | Runs the notebook and connects to SQLite |
| Jupyter Notebook | Interactive environment for learning and practising |
| SQLite (`sqlite3`) | Creates and queries the sample relational database |
| Pandas | Displays SQL query results and supports further analysis |

`sqlite3` is part of Python's standard library. Install Jupyter Notebook and Pandas if they are not already available:

```bash
pip install notebook pandas
```

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open `SQL_Essentials_for_Data_Science.ipynb` and run the cells from top to bottom.

## Dataset and database design

The notebook creates a small sample sales database with three tables. The data is fictional and intended for practice.

### 1. customers

Stores customer information.

| Column | Description |
|---|---|
| `customer_id` | Unique customer identifier (primary key) |
| `customer_name` | Customer name |
| `city` | Customer city |

### 2. products

Stores product information.

| Column | Description |
|---|---|
| `product_id` | Unique product identifier (primary key) |
| `product_name` | Product name |
| `category` | Product category |
| `price` | Unit price |

### 3. orders

Stores transaction information and connects customers to products.

| Column | Description |
|---|---|
| `order_id` | Unique order identifier (primary key) |
| `customer_id` | Customer who placed the order (foreign key) |
| `product_id` | Product included in the order (foreign key) |
| `order_date` | Date of the order |
| `quantity` | Number of units ordered |
| `status` | Order status |

### Table relationships

- One customer can place multiple orders.
- One product can appear in multiple orders.
- Each order record refers to one customer and one product.

The notebook uses these relationships to practise joining tables.

## Topics and practice coverage

### SELECT – retrieving data

Learn to retrieve all columns or choose only the columns needed for a question.

```sql
SELECT customer_name, city
FROM customers;
```

### WHERE – filtering data

Learn to filter rows using conditions and combine multiple conditions.

```sql
SELECT product_name, price
FROM products
WHERE price > 1000;
```

### ORDER BY, DISTINCT and LIMIT

Practise sorting records, returning unique values and limiting the number of results.

```sql
SELECT DISTINCT city
FROM customers
ORDER BY city;
```

### Aggregate functions and GROUP BY

Calculate counts, totals and averages for groups of records.

```sql
SELECT status, COUNT(*) AS total_orders
FROM orders
GROUP BY status;
```

### HAVING – filtering grouped results

Use `HAVING` when the condition depends on an aggregate calculation.

```sql
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) >= 2;
```

### JOIN – combining tables

Combine information from related tables using their key columns.

```sql
SELECT
    o.order_id,
    c.customer_name,
    p.product_name,
    o.quantity
FROM orders AS o
INNER JOIN customers AS c
    ON o.customer_id = c.customer_id
INNER JOIN products AS p
    ON o.product_id = p.product_id;
```

The notebook also demonstrates `LEFT JOIN` to retain all customers, including those without matching orders.

## Practical exercises

The notebook includes exercises with solutions covering:

1. Finding products priced above a specified amount.
2. Counting orders by status.
3. Calculating delivered order value by product category.
4. Counting orders for every customer, including customers with no orders.
5. Finding customers with at least two orders.

Try each exercise independently before checking the solution. Change the conditions, sort order or selected columns to test your understanding.

## Why SQL matters alongside Python

SQL and Python solve related but different parts of a data task.

| SQL | Python |
|---|---|
| Retrieves data from relational databases | Analyses and transforms retrieved data |
| Filters records close to where data is stored | Supports more complex data-processing workflows |
| Groups and aggregates data through queries | Supports statistical analysis and visualisation |
| Joins related database tables | Supports modelling and machine learning |

A typical workflow might look like this:

1. Identify the data required for a business or analytical question.
2. Use SQL to select, filter and join the relevant database tables.
3. Load the query result into Pandas.
4. Clean, explore and visualise the data using Python.
5. Prepare suitable features for statistical analysis or machine learning.

SQL does not replace Python, and Python does not replace SQL. They are complementary skills.

## Suggested improvements

Once you are comfortable with the exercises, try extending the project:

- Add more customers, products and orders.
- Create queries using `LIKE`, `IN`, `IS NULL` and date filters.
- Practise `CASE WHEN` for conditional categories.
- Explore subqueries and Common Table Expressions (CTEs).
- Learn window functions such as `ROW_NUMBER()` and `RANK()`.
- Build a small sales analysis report using SQL and Pandas.
- Connect Python to a local SQLite database file instead of an in-memory database.

## Key takeaway

SQL is an important foundation for working with structured data. Understanding how to retrieve, filter, group and join records makes it easier to work with real-world datasets. Practising SQL alongside Python is a useful step towards building stronger Data Science and Machine Learning fundamentals.

---

**Learning focus:** SQL fundamentals for Data Science  
**Practice environment:** Jupyter Notebook + SQLite  
**Level:** Beginner  
