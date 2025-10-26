# Quick Start Guide

## 5-Minute Setup Instructions

### Step 1: Install Python Package (30 seconds)
```bash
pip install mysql-connector-python
```

### Step 2: Setup MySQL Database (2 minutes)

**Option A - Using MySQL Workbench:**
1. Open MySQL Workbench
2. Click "File" → "Open SQL Script"
3. Navigate to `database/library.sql`
4. Click "Execute" (⚡ icon)

**Option B - Using MySQL Command Line:**
```bash
mysql -u root -p
source C:/Users/hamma/OneDrive/Desktop/library_management_system/database/library.sql
exit
```

### Step 3: Configure Database Password (1 minute)

Open `src/db_connect.py` and update line 18:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_PASSWORD_HERE',  # ← Change this!
    'database': 'library_db'
}
```

### Step 4: Run the Application (30 seconds)

```bash
cd src
python main.py
```

---

## Testing the System

1. When application starts, it will test database connection
2. Try option 2 to view sample books
3. Try option 7 to view currently issued books
4. Try option 8 to view activity log

---

## Common Issues

### "No module named 'mysql'"
**Solution:** Run `pip install mysql-connector-python`

### "Access denied for user"
**Solution:** Update password in `src/db_connect.py`

### "Unknown database 'library_db'"
**Solution:** Run the `library.sql` file in MySQL

---

## Sample Data Included

The database comes with 10 sample books:
- Fiction: To Kill a Mockingbird, The Alchemist
- Fantasy: Harry Potter, The Hobbit
- Technology: Python Programming, Data Structures, Clean Code
- And more...

---

## File Structure Check

Verify you have these files:
```
✓ src/main.py
✓ src/functions.py
✓ src/db_connect.py
✓ database/library.sql
✓ ui/index.html
✓ ui/dark.css
✓ README.md
```

The `logs/` folder will be created automatically when you run the application.

---

## Next Steps

After successful setup:
1. Explore all menu options (0-9)
2. Add your own books
3. Practice issue/return operations
4. Check the activity log
5. Open `ui/index.html` to see the web interface

---

**Enjoy your Library Management System!** 📚
