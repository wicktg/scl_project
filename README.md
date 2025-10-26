# Library Management System

**Class 12 Computer Science Exhibition Project**

A comprehensive library management system built with Python, MySQL, and modern web technologies.

---

## Features

### Core Functionality
- **Book Management**: Add, view, search, and delete books
- **Issue/Return System**: Track book borrowing and returns
- **Student Records**: Maintain records of issued books
- **Activity Logging**: Automatic file-based logging with timestamps
- **Database Integration**: MySQL database for persistent storage

### User Interfaces
- **Console UI**: Clean, menu-driven terminal interface
- **Web UI**: Dark, minimal, and sleek HTML/CSS interface

---

## Project Structure

```
library_management_system/
│
├── src/
│   ├── main.py           # Main console application
│   ├── functions.py      # Core library functions
│   └── db_connect.py     # Database connection module
│
├── database/
│   └── library.sql       # Database schema and sample data
│
├── logs/
│   └── actions.txt       # Activity log (auto-generated)
│
├── ui/
│   ├── index.html        # Web interface
│   └── dark.css          # Dark theme stylesheet
│
└── README.md             # This file
```

---

## Installation & Setup

### Prerequisites
1. **Python 3.x** installed on your system
2. **MySQL Server** installed and running
3. **mysql-connector-python** package

### Step 1: Install Python MySQL Connector

Open Command Prompt/Terminal and run:

```bash
pip install mysql-connector-python
```

### Step 2: Setup MySQL Database

1. Open MySQL Workbench or MySQL Command Line Client
2. Navigate to the `database` folder
3. Run the `library.sql` file:

```sql
SOURCE C:/Users/hamma/OneDrive/Desktop/library_management_system/database/library.sql
```

Or copy-paste the contents of `library.sql` into MySQL and execute.

### Step 3: Configure Database Connection

Open `src/db_connect.py` and update the database configuration:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',           # Your MySQL username
    'password': '',           # Your MySQL password
    'database': 'library_db'
}
```

### Step 4: Test Database Connection

Navigate to the `src` folder and run:

```bash
cd src
python db_connect.py
```

You should see:
```
✅ Successfully connected to MySQL Database
   MySQL Server version: X.X.X
   Connected to database: library_db
```

---

## Running the Application

### Console Interface

Navigate to the `src` folder and run:

```bash
cd src
python main.py
```

You'll see a menu with the following options:

```
┌─────────────────── MAIN MENU ───────────────────┐
│                                                  │
│  1. 📚 Add New Book                              │
│  2. 📖 View All Books                            │
│  3. 🔍 Search Book                               │
│  4. 📤 Issue Book                                │
│  5. 📥 Return Book                               │
│  6. 🗑️  Delete Book                              │
│  7. 📋 View Issued Books                         │
│  8. 📜 View Activity Log                         │
│  9. 🔧 Test Database Connection                  │
│  0. 🚪 Exit                                       │
│                                                  │
└──────────────────────────────────────────────────┘
```

### Web Interface

Simply open `ui/index.html` in your web browser:

```bash
cd ui
start index.html
```

**Note**: The web interface is currently a static demo. To make it functional, you would need to:
- Create a Python Flask/Django backend
- Add API endpoints to connect to the database
- Implement AJAX calls from the frontend

---

## Database Schema

### Books Table
```sql
CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    genre VARCHAR(50) NOT NULL,
    quantity INT NOT NULL DEFAULT 0
);
```

### Issued Books Table
```sql
CREATE TABLE issued_books (
    issue_id INT PRIMARY KEY AUTO_INCREMENT,
    book_id INT NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    issue_date DATE NOT NULL,
    return_date DATE DEFAULT NULL,
    FOREIGN KEY (book_id) REFERENCES books(id)
);
```

---

## Usage Examples

### Adding a Book
1. Select option 1 from the menu
2. Enter book details (title, author, genre, quantity)
3. Book is added to database and action is logged

### Issuing a Book
1. Select option 4 from the menu
2. Enter book ID and student name
3. Book quantity is decreased and issue record is created
4. Action is logged with timestamp

### Returning a Book
1. Select option 5 from the menu
2. Enter the issue ID
3. Return date is recorded and book quantity is increased
4. Days borrowed is calculated automatically

### Searching Books
1. Select option 3 from the menu
2. Choose search criteria (title/author/genre)
3. Enter search term
4. Matching books are displayed

---

## File Handling

All actions are automatically logged to `logs/actions.txt` with timestamps:

```
[2025-10-26 14:32:15] Added book: 'Clean Code' by Robert C. Martin (ID: 11, Qty: 5)
[2025-10-26 14:28:42] Issued book: 'Python Programming' (ID: 6) to Rahul Sharma
[2025-10-26 14:15:30] Returned book: 'The Alchemist' from Sneha Singh
```

---

## Code Highlights

### Modular Design
- `db_connect.py`: Handles all database connections
- `functions.py`: Contains all business logic
- `main.py`: User interface and menu system

### Error Handling
- Database connection errors
- Invalid user inputs
- File handling exceptions
- SQL query errors

### Best Practices
- Parameterized SQL queries (prevents SQL injection)
- Input validation
- Comprehensive comments
- Clean code structure
- Transaction management

---

## Troubleshooting

### Database Connection Failed
- Verify MySQL server is running
- Check username and password in `db_connect.py`
- Ensure `library_db` database exists
- Check firewall settings

### Import Errors
- Install mysql-connector-python: `pip install mysql-connector-python`
- Ensure Python is in system PATH

### Log File Issues
- `logs` folder is created automatically
- Check write permissions for the directory

---

## Technologies Used

- **Backend**: Python 3.x
- **Database**: MySQL 8.x
- **Python Libraries**: mysql-connector-python
- **Frontend**: HTML5, CSS3, JavaScript (ES6)
- **File Handling**: Python built-in file operations

---

## Future Enhancements

- Connect web UI to Python backend (Flask/Django)
- Add user authentication
- Generate reports (PDF/Excel)
- Send email notifications for overdue books
- Barcode scanning integration
- Fine calculation for late returns
- Advanced search filters

---

## Credits

**Class 12 Computer Science Project**
Built with Python, MySQL & Web Technologies

---

## License

This is an educational project for Class 12 Computer Science exhibition.
Free to use and modify for learning purposes.

---

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Test database connection using option 9
4. Verify all prerequisites are installed

**Happy Learning!** 📚
