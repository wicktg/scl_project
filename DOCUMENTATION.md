# Library Management System - Complete Documentation

## Table of Contents
1. [System Overview](#system-overview)
2. [Technical Architecture](#technical-architecture)
3. [Module Details](#module-details)
4. [Database Design](#database-design)
5. [Function Reference](#function-reference)
6. [User Guide](#user-guide)
7. [Code Examples](#code-examples)

---

## System Overview

### Purpose
A comprehensive library management system designed for Class 12 Computer Science exhibition, demonstrating:
- Python programming concepts
- MySQL database integration
- File handling operations
- Modular code design
- User interface development

### Key Features
- **CRUD Operations**: Complete Create, Read, Update, Delete functionality
- **Transaction Management**: Issue and return books with date tracking
- **Search Functionality**: Multi-criteria search (title, author, genre)
- **Activity Logging**: Timestamp-based file logging
- **Dual Interface**: Console and web-based UI

---

## Technical Architecture

### Technology Stack
```
┌─────────────────────────────────┐
│      User Interfaces            │
├─────────────────┬───────────────┤
│   Console UI    │    Web UI     │
│   (main.py)     │ (index.html)  │
└────────┬────────┴───────────────┘
         │
┌────────▼────────────────────────┐
│   Business Logic Layer          │
│   (functions.py)                │
└────────┬────────────────────────┘
         │
┌────────▼────────────────────────┐
│   Database Layer                │
│   (db_connect.py)               │
└────────┬────────────────────────┘
         │
┌────────▼────────────────────────┐
│   MySQL Database                │
│   (library_db)                  │
└─────────────────────────────────┘
         │
┌────────▼────────────────────────┐
│   File System                   │
│   (logs/actions.txt)            │
└─────────────────────────────────┘
```

### Design Patterns
- **Separation of Concerns**: UI, Business Logic, and Data Access are separate
- **Modular Design**: Each function has a single responsibility
- **DRY Principle**: Database connection logic is centralized
- **Error Handling**: Comprehensive try-except blocks

---

## Module Details

### 1. db_connect.py
**Purpose**: Database connection and query execution

**Functions**:
- `get_connection()`: Creates MySQL connection
- `test_connection()`: Verifies database connectivity
- `execute_query()`: Executes SQL with parameterized queries

**Key Concepts**:
- Connection pooling
- Error handling
- Parameterized queries (SQL injection prevention)

```python
# Example Usage
from db_connect import get_connection

connection = get_connection()
if connection:
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM books")
    results = cursor.fetchall()
    cursor.close()
    connection.close()
```

### 2. functions.py
**Purpose**: Core business logic for all library operations

**Functions**:
| Function | Purpose | Database Operations |
|----------|---------|---------------------|
| `log_action()` | File logging | None (File I/O) |
| `add_book()` | Add new book | INSERT into books |
| `view_books()` | Display all books | SELECT from books |
| `search_book()` | Search by criteria | SELECT with LIKE |
| `issue_book()` | Issue book to student | INSERT into issued_books, UPDATE books |
| `return_book()` | Process book return | UPDATE issued_books, UPDATE books |
| `delete_book()` | Remove book | DELETE from books |
| `view_issued_books()` | Show active issues | SELECT with JOIN |
| `view_logs()` | Display log file | None (File I/O) |

**Key Concepts**:
- Transaction management
- Data validation
- User input handling
- File operations (append, read)

### 3. main.py
**Purpose**: User interface and application control flow

**Features**:
- Menu-driven interface
- User input validation
- Screen management
- Graceful error handling
- Application lifecycle management

**Key Concepts**:
- Event loop
- Exception handling (including KeyboardInterrupt)
- Console formatting
- Cross-platform compatibility

---

## Database Design

### Entity-Relationship Diagram

```
┌─────────────────────┐
│      BOOKS          │
├─────────────────────┤
│ PK  id             │
│     title          │
│     author         │
│     genre          │
│     quantity       │
└──────────┬──────────┘
           │
           │ 1
           │
           │ N
┌──────────▼──────────┐
│   ISSUED_BOOKS      │
├─────────────────────┤
│ PK  issue_id       │
│ FK  book_id        │
│     student_name   │
│     issue_date     │
│     return_date    │
└─────────────────────┘
```

### Table Specifications

#### BOOKS Table
```sql
Field      Type          Null    Key    Default    Extra
------------------------------------------------------
id         INT           NO      PRI    NULL       auto_increment
title      VARCHAR(200)  NO             NULL
author     VARCHAR(100)  NO             NULL
genre      VARCHAR(50)   NO             NULL
quantity   INT           NO             0
```

**Constraints**:
- PRIMARY KEY: id
- CHECK: quantity >= 0

**Sample Data**:
```sql
+----+------------------------+------------------+-----------+----------+
| id | title                  | author           | genre     | quantity |
+----+------------------------+------------------+-----------+----------+
|  1 | To Kill a Mockingbird  | Harper Lee       | Fiction   |        5 |
|  2 | 1984                   | George Orwell    | SciFi     |        3 |
+----+------------------------+------------------+-----------+----------+
```

#### ISSUED_BOOKS Table
```sql
Field         Type          Null    Key    Default    Extra
-----------------------------------------------------------
issue_id      INT           NO      PRI    NULL       auto_increment
book_id       INT           NO      FOR    NULL
student_name  VARCHAR(100)  NO             NULL
issue_date    DATE          NO             NULL
return_date   DATE          YES            NULL
```

**Constraints**:
- PRIMARY KEY: issue_id
- FOREIGN KEY: book_id REFERENCES books(id) ON DELETE CASCADE

**Sample Data**:
```sql
+----------+---------+---------------+------------+-------------+
| issue_id | book_id | student_name  | issue_date | return_date |
+----------+---------+---------------+------------+-------------+
|      101 |       2 | Priya Patel   | 2025-02-01 | NULL        |
|      102 |       4 | Amit Kumar    | 2025-02-10 | 2025-02-24  |
+----------+---------+---------------+------------+-------------+
```

---

## Function Reference

### add_book()
**Purpose**: Add a new book to the library

**Input Requirements**:
- Title (string, required)
- Author (string, required)
- Genre (string, required)
- Quantity (integer, >= 0)

**Process Flow**:
1. Validate all inputs
2. Execute INSERT query
3. Get auto-generated book ID
4. Log action with timestamp
5. Display success message

**SQL Query**:
```sql
INSERT INTO books (title, author, genre, quantity)
VALUES (%s, %s, %s, %s)
```

**Log Entry**:
```
[2025-10-26 14:32:15] Added book: 'Clean Code' by Robert C. Martin (ID: 11, Qty: 5)
```

### issue_book()
**Purpose**: Issue a book to a student

**Input Requirements**:
- Book ID (integer, must exist)
- Student Name (string, required)

**Process Flow**:
1. Verify book exists
2. Check available quantity > 0
3. Insert issue record
4. Decrease book quantity by 1
5. Log action
6. Display issue details

**SQL Queries**:
```sql
-- Check availability
SELECT title, quantity FROM books WHERE id = %s

-- Record issue
INSERT INTO issued_books (book_id, student_name, issue_date)
VALUES (%s, %s, %s)

-- Update quantity
UPDATE books SET quantity = quantity - 1 WHERE id = %s
```

**Transaction Handling**: Both queries must succeed or both fail

### return_book()
**Purpose**: Process the return of an issued book

**Input Requirements**:
- Issue ID (integer, must exist and not already returned)

**Process Flow**:
1. Verify issue record exists
2. Check if already returned
3. Update return date
4. Increase book quantity by 1
5. Calculate days borrowed
6. Log action
7. Display return details

**SQL Queries**:
```sql
-- Get issue details
SELECT ib.book_id, b.title, ib.student_name, ib.issue_date, ib.return_date
FROM issued_books ib
JOIN books b ON ib.book_id = b.id
WHERE ib.issue_id = %s

-- Update return date
UPDATE issued_books SET return_date = %s WHERE issue_id = %s

-- Restore quantity
UPDATE books SET quantity = quantity + 1 WHERE id = %s
```

**Calculation**:
```python
days_borrowed = (return_date - issue_date).days
```

### search_book()
**Purpose**: Search books by multiple criteria

**Search Types**:
1. By Title (partial match)
2. By Author (partial match)
3. By Genre (partial match)

**SQL Queries**:
```sql
-- Title search
SELECT id, title, author, genre, quantity
FROM books
WHERE title LIKE %s

-- Author search
SELECT id, title, author, genre, quantity
FROM books
WHERE author LIKE %s

-- Genre search
SELECT id, title, author, genre, quantity
FROM books
WHERE genre LIKE %s
```

**Note**: Uses `%pattern%` for partial matching

---

## User Guide

### Starting the Application

1. **Open Command Prompt/Terminal**
   ```bash
   cd c:\Users\hamma\OneDrive\Desktop\library_management_system\src
   ```

2. **Run the program**
   ```bash
   python main.py
   ```

3. **Database Connection Test**
   - Automatically runs on startup
   - Shows MySQL version and connected database
   - If failed, check `db_connect.py` configuration

### Menu Navigation

**Main Menu Options**:
```
1. Add New Book      → Add a book to library
2. View All Books    → Display complete catalog
3. Search Book       → Find books by criteria
4. Issue Book        → Lend book to student
5. Return Book       → Process book return
6. Delete Book       → Remove book from library
7. View Issued Books → Show active borrowings
8. View Activity Log → Display recent actions
9. Test DB Connection→ Verify MySQL connectivity
0. Exit              → Close application
```

### Common Workflows

#### Workflow 1: Adding and Issuing a New Book
1. Select option **1** (Add New Book)
2. Enter: Title = "Python Cookbook"
3. Enter: Author = "David Beazley"
4. Enter: Genre = "Technology"
5. Enter: Quantity = 5
6. Note the book ID (e.g., 15)
7. Select option **4** (Issue Book)
8. Enter: Book ID = 15
9. Enter: Student Name = "Rahul Sharma"
10. View option **7** to confirm issue

#### Workflow 2: Searching and Deleting a Book
1. Select option **3** (Search Book)
2. Choose: 1 (Search by Title)
3. Enter: "Python"
4. Note books matching "Python"
5. Select option **6** (Delete Book)
6. Enter book ID to delete
7. Confirm deletion with "yes"

#### Workflow 3: Returning a Book
1. Select option **7** (View Issued Books)
2. Note the Issue ID of book to return
3. Select option **5** (Return Book)
4. Enter the Issue ID
5. System calculates days borrowed
6. View option **8** to see log entry

### Activity Log Format

**Log File Location**: `logs/actions.txt`

**Entry Format**:
```
[YYYY-MM-DD HH:MM:SS] Action description
```

**Example Entries**:
```
[2025-10-26 14:32:15] System started
[2025-10-26 14:33:42] Added book: 'Clean Code' by Robert C. Martin (ID: 11, Qty: 5)
[2025-10-26 14:35:18] Issued book: 'Python Programming' (ID: 6) to Rahul Sharma (Issue ID: 105)
[2025-10-26 14:38:55] Returned book: 'The Alchemist' (ID: 5) from Sneha Singh (Issue ID: 103)
[2025-10-26 14:40:22] Searched books by author: 'Rowling'
[2025-10-26 14:42:10] Deleted book: 'Old Book' by Unknown (ID: 99)
[2025-10-26 14:45:00] System exited
```

---

## Code Examples

### Example 1: Manual Database Query
```python
from db_connect import get_connection

# Connect to database
connection = get_connection()
cursor = connection.cursor()

# Execute query
cursor.execute("SELECT COUNT(*) FROM books WHERE quantity > 0")
result = cursor.fetchone()

print(f"Books in stock: {result[0]}")

# Clean up
cursor.close()
connection.close()
```

### Example 2: Reading Log File
```python
import os

# Build log file path
logs_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')
log_file = os.path.join(logs_dir, 'actions.txt')

# Read last 10 entries
with open(log_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for line in lines[-10:]:
        print(line.strip())
```

### Example 3: Calculating Overdue Books
```python
from datetime import date, timedelta
from db_connect import get_connection

# Set due period (e.g., 14 days)
DUE_PERIOD = 14

connection = get_connection()
cursor = connection.cursor()

# Find books issued more than 14 days ago and not returned
query = """
    SELECT ib.issue_id, b.title, ib.student_name, ib.issue_date,
           DATEDIFF(CURDATE(), ib.issue_date) as days_out
    FROM issued_books ib
    JOIN books b ON ib.book_id = b.id
    WHERE ib.return_date IS NULL
    AND DATEDIFF(CURDATE(), ib.issue_date) > %s
    ORDER BY days_out DESC
"""

cursor.execute(query, (DUE_PERIOD,))
overdue = cursor.fetchall()

print(f"Overdue Books (>{DUE_PERIOD} days):")
print("-" * 80)
for record in overdue:
    issue_id, title, student, issue_date, days_out = record
    print(f"ID: {issue_id} | {title} | {student} | {days_out} days")

cursor.close()
connection.close()
```

---

## Error Handling

### Common Errors and Solutions

**Error**: `ModuleNotFoundError: No module named 'mysql'`
- **Cause**: mysql-connector-python not installed
- **Solution**: `pip install mysql-connector-python`

**Error**: `Error 1045: Access denied for user 'root'@'localhost'`
- **Cause**: Incorrect MySQL password
- **Solution**: Update password in `db_connect.py`

**Error**: `Error 1049: Unknown database 'library_db'`
- **Cause**: Database not created
- **Solution**: Run `library.sql` in MySQL

**Error**: `Error 1452: Cannot add or update a child row`
- **Cause**: Foreign key constraint violation
- **Solution**: Ensure book_id exists before issuing

**Error**: `FileNotFoundError: [Errno 2] No such file or directory`
- **Cause**: Logs directory doesn't exist
- **Solution**: Directory created automatically; check permissions

---

## Best Practices Demonstrated

### 1. SQL Injection Prevention
```python
# ❌ WRONG (vulnerable to SQL injection)
query = f"SELECT * FROM books WHERE title = '{user_input}'"

# ✅ CORRECT (parameterized query)
query = "SELECT * FROM books WHERE title = %s"
cursor.execute(query, (user_input,))
```

### 2. Resource Management
```python
# Always close connections
connection = get_connection()
try:
    cursor = connection.cursor()
    # ... operations ...
finally:
    cursor.close()
    connection.close()
```

### 3. Input Validation
```python
# Validate before processing
if quantity < 0:
    print("Error: Quantity cannot be negative!")
    return

if not title or not author:
    print("Error: All fields are required!")
    return
```

### 4. Error Messages
```python
# User-friendly error messages
try:
    # ... database operation ...
except Error as e:
    print(f"❌ Database error: {e}")
    print("💡 Tip: Check your database connection")
```

---

## Appendix

### SQL Commands Cheat Sheet

```sql
-- View all books
SELECT * FROM books;

-- View available books only
SELECT * FROM books WHERE quantity > 0;

-- View currently issued books
SELECT ib.issue_id, b.title, ib.student_name, ib.issue_date
FROM issued_books ib
JOIN books b ON ib.book_id = b.id
WHERE ib.return_date IS NULL;

-- Count books by genre
SELECT genre, COUNT(*) as count, SUM(quantity) as total_copies
FROM books
GROUP BY genre;

-- Most popular books (most issued)
SELECT b.title, COUNT(ib.issue_id) as times_issued
FROM books b
LEFT JOIN issued_books ib ON b.id = ib.book_id
GROUP BY b.id
ORDER BY times_issued DESC;
```

### Python File Handling Reference

```python
# Write/Append to file
with open('file.txt', 'a') as f:
    f.write("New line\n")

# Read entire file
with open('file.txt', 'r') as f:
    content = f.read()

# Read line by line
with open('file.txt', 'r') as f:
    for line in f:
        print(line.strip())

# Read last N lines
with open('file.txt', 'r') as f:
    lines = f.readlines()
    for line in lines[-10:]:
        print(line)
```

---

**End of Documentation**

For questions or support, refer to README.md and QUICK_START.md
