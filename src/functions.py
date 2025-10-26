"""
============================================
LIBRARY MANAGEMENT SYSTEM - CORE FUNCTIONS
Class 12 Computer Science Project
============================================
This module contains all the main functions for
managing books, issuing, returning, and logging actions.
"""

import os
from datetime import datetime, date
from db_connect import get_connection
from mysql.connector import Error


# ============================================
# FILE HANDLING - LOG ACTIONS
# ============================================

def log_action(action):
    """
    Logs an action to the actions.txt file with timestamp.

    Parameters:
        action (str): Description of the action performed

    File Format:
        [YYYY-MM-DD HH:MM:SS] Action description
    """
    try:
        # Get the logs directory path
        logs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')

        # Create logs directory if it doesn't exist
        os.makedirs(logs_dir, exist_ok=True)

        # Full path to log file
        log_file = os.path.join(logs_dir, 'actions.txt')

        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Write to log file (append mode)
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] {action}\n")

    except Exception as e:
        print(f"⚠️  Warning: Could not write to log file: {e}")


# ============================================
# FUNCTION 1: ADD NEW BOOK
# ============================================

def add_book():
    """
    Adds a new book to the library database.
    Takes user input for book details and inserts into books table.
    """
    print("\n" + "=" * 50)
    print("📚 ADD NEW BOOK")
    print("=" * 50)

    try:
        # Get book details from user
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        genre = input("Enter genre (e.g., Fiction, Technology): ").strip()
        quantity = int(input("Enter quantity: "))

        # Validate inputs
        if not title or not author or not genre:
            print("\n❌ Error: All fields are required!")
            return

        if quantity < 0:
            print("\n❌ Error: Quantity cannot be negative!")
            return

        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # SQL query to insert new book
        query = """
            INSERT INTO books (title, author, genre, quantity)
            VALUES (%s, %s, %s, %s)
        """
        values = (title, author, genre, quantity)

        # Execute query
        cursor.execute(query, values)
        connection.commit()

        # Get the ID of newly inserted book
        book_id = cursor.lastrowid

        print(f"\n✅ Book added successfully! (ID: {book_id})")

        # Log the action
        log_action(f"Added book: '{title}' by {author} (ID: {book_id}, Qty: {quantity})")

        # Clean up
        cursor.close()
        connection.close()

    except ValueError:
        print("\n❌ Error: Please enter a valid number for quantity!")
    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 2: VIEW ALL BOOKS
# ============================================

def view_books():
    """
    Displays all books in the library with their details.
    Shows book ID, title, author, genre, and available quantity.
    """
    print("\n" + "=" * 50)
    print("📖 ALL BOOKS IN LIBRARY")
    print("=" * 50)

    try:
        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # SQL query to fetch all books
        query = "SELECT id, title, author, genre, quantity FROM books ORDER BY id"
        cursor.execute(query)

        # Fetch all results
        books = cursor.fetchall()

        # Check if any books exist
        if not books:
            print("\n📭 No books found in the library.")
        else:
            # Display table header
            print(f"\n{'ID':<5} {'Title':<35} {'Author':<20} {'Genre':<15} {'Qty':<5}")
            print("-" * 85)

            # Display each book
            for book in books:
                book_id, title, author, genre, quantity = book
                # Truncate long titles for better display
                title_display = title[:32] + "..." if len(title) > 35 else title
                author_display = author[:17] + "..." if len(author) > 20 else author

                print(f"{book_id:<5} {title_display:<35} {author_display:<20} {genre:<15} {quantity:<5}")

            print(f"\nTotal books: {len(books)}")

        # Log the action
        log_action("Viewed all books")

        # Clean up
        cursor.close()
        connection.close()

    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 3: SEARCH BOOK
# ============================================

def search_book():
    """
    Searches for books by title, author, or genre.
    Displays matching results.
    """
    print("\n" + "=" * 50)
    print("🔍 SEARCH BOOKS")
    print("=" * 50)

    print("\nSearch by:")
    print("1. Title")
    print("2. Author")
    print("3. Genre")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice not in ['1', '2', '3']:
        print("\n❌ Invalid choice!")
        return

    search_term = input("Enter search term: ").strip()

    if not search_term:
        print("\n❌ Search term cannot be empty!")
        return

    try:
        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # Build query based on search type
        if choice == '1':
            query = "SELECT id, title, author, genre, quantity FROM books WHERE title LIKE %s"
            field_name = "title"
        elif choice == '2':
            query = "SELECT id, title, author, genre, quantity FROM books WHERE author LIKE %s"
            field_name = "author"
        else:
            query = "SELECT id, title, author, genre, quantity FROM books WHERE genre LIKE %s"
            field_name = "genre"

        # Execute search (% wildcards for partial matching)
        cursor.execute(query, (f"%{search_term}%",))
        books = cursor.fetchall()

        # Display results
        if not books:
            print(f"\n📭 No books found matching '{search_term}' in {field_name}.")
        else:
            print(f"\n✅ Found {len(books)} book(s):\n")
            print(f"{'ID':<5} {'Title':<35} {'Author':<20} {'Genre':<15} {'Qty':<5}")
            print("-" * 85)

            for book in books:
                book_id, title, author, genre, quantity = book
                title_display = title[:32] + "..." if len(title) > 35 else title
                author_display = author[:17] + "..." if len(author) > 20 else author
                print(f"{book_id:<5} {title_display:<35} {author_display:<20} {genre:<15} {quantity:<5}")

        # Log the action
        log_action(f"Searched books by {field_name}: '{search_term}'")

        # Clean up
        cursor.close()
        connection.close()

    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 4: ISSUE BOOK
# ============================================

def issue_book():
    """
    Issues a book to a student.
    Decreases book quantity and records the transaction.
    """
    print("\n" + "=" * 50)
    print("📤 ISSUE BOOK")
    print("=" * 50)

    try:
        # Get input from user
        book_id = int(input("Enter book ID to issue: "))
        student_name = input("Enter student name: ").strip()

        if not student_name:
            print("\n❌ Student name cannot be empty!")
            return

        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # Check if book exists and has available copies
        cursor.execute("SELECT title, quantity FROM books WHERE id = %s", (book_id,))
        book = cursor.fetchone()

        if not book:
            print(f"\n❌ Book with ID {book_id} not found!")
            cursor.close()
            connection.close()
            return

        title, quantity = book

        if quantity <= 0:
            print(f"\n❌ Book '{title}' is currently out of stock!")
            cursor.close()
            connection.close()
            return

        # Issue the book
        issue_date = date.today()

        # Insert into issued_books table
        cursor.execute("""
            INSERT INTO issued_books (book_id, student_name, issue_date)
            VALUES (%s, %s, %s)
        """, (book_id, student_name, issue_date))

        # Decrease quantity in books table
        cursor.execute("""
            UPDATE books SET quantity = quantity - 1 WHERE id = %s
        """, (book_id,))

        connection.commit()

        issue_id = cursor.lastrowid

        print(f"\n✅ Book '{title}' issued successfully to {student_name}!")
        print(f"   Issue ID: {issue_id}")
        print(f"   Issue Date: {issue_date}")

        # Log the action
        log_action(f"Issued book: '{title}' (ID: {book_id}) to {student_name} (Issue ID: {issue_id})")

        # Clean up
        cursor.close()
        connection.close()

    except ValueError:
        print("\n❌ Error: Please enter a valid book ID!")
    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 5: RETURN BOOK
# ============================================

def return_book():
    """
    Processes the return of an issued book.
    Updates return date and increases book quantity.
    """
    print("\n" + "=" * 50)
    print("📥 RETURN BOOK")
    print("=" * 50)

    try:
        # Get issue ID
        issue_id = int(input("Enter issue ID: "))

        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # Check if issue record exists and book is not yet returned
        cursor.execute("""
            SELECT ib.book_id, b.title, ib.student_name, ib.issue_date, ib.return_date
            FROM issued_books ib
            JOIN books b ON ib.book_id = b.id
            WHERE ib.issue_id = %s
        """, (issue_id,))

        record = cursor.fetchone()

        if not record:
            print(f"\n❌ No issue record found with ID {issue_id}!")
            cursor.close()
            connection.close()
            return

        book_id, title, student_name, issue_date, return_date = record

        if return_date is not None:
            print(f"\n⚠️  This book was already returned on {return_date}!")
            cursor.close()
            connection.close()
            return

        # Process return
        return_date = date.today()

        # Update return date in issued_books
        cursor.execute("""
            UPDATE issued_books SET return_date = %s WHERE issue_id = %s
        """, (return_date, issue_id))

        # Increase quantity in books table
        cursor.execute("""
            UPDATE books SET quantity = quantity + 1 WHERE id = %s
        """, (book_id,))

        connection.commit()

        # Calculate days borrowed
        days_borrowed = (return_date - issue_date).days

        print(f"\n✅ Book '{title}' returned successfully!")
        print(f"   Borrowed by: {student_name}")
        print(f"   Issue Date: {issue_date}")
        print(f"   Return Date: {return_date}")
        print(f"   Days Borrowed: {days_borrowed}")

        # Log the action
        log_action(f"Returned book: '{title}' (ID: {book_id}) from {student_name} (Issue ID: {issue_id})")

        # Clean up
        cursor.close()
        connection.close()

    except ValueError:
        print("\n❌ Error: Please enter a valid issue ID!")
    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 6: DELETE BOOK
# ============================================

def delete_book():
    """
    Deletes a book from the library database.
    Requires confirmation before deletion.
    """
    print("\n" + "=" * 50)
    print("🗑️  DELETE BOOK")
    print("=" * 50)

    try:
        # Get book ID to delete
        book_id = int(input("Enter book ID to delete: "))

        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # Check if book exists
        cursor.execute("SELECT title, author FROM books WHERE id = %s", (book_id,))
        book = cursor.fetchone()

        if not book:
            print(f"\n❌ Book with ID {book_id} not found!")
            cursor.close()
            connection.close()
            return

        title, author = book

        # Confirm deletion
        print(f"\n⚠️  You are about to delete:")
        print(f"   Title: {title}")
        print(f"   Author: {author}")
        confirm = input("\nAre you sure? (yes/no): ").strip().lower()

        if confirm != 'yes':
            print("\n❌ Deletion cancelled.")
            cursor.close()
            connection.close()
            return

        # Delete the book
        cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
        connection.commit()

        print(f"\n✅ Book '{title}' deleted successfully!")

        # Log the action
        log_action(f"Deleted book: '{title}' by {author} (ID: {book_id})")

        # Clean up
        cursor.close()
        connection.close()

    except ValueError:
        print("\n❌ Error: Please enter a valid book ID!")
    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 7: VIEW ISSUED BOOKS
# ============================================

def view_issued_books():
    """
    Displays all currently issued books (not yet returned).
    """
    print("\n" + "=" * 50)
    print("📋 CURRENTLY ISSUED BOOKS")
    print("=" * 50)

    try:
        # Connect to database
        connection = get_connection()
        if not connection:
            return

        cursor = connection.cursor()

        # Query to get all issued books (return_date is NULL)
        query = """
            SELECT ib.issue_id, b.title, ib.student_name, ib.issue_date
            FROM issued_books ib
            JOIN books b ON ib.book_id = b.id
            WHERE ib.return_date IS NULL
            ORDER BY ib.issue_date DESC
        """
        cursor.execute(query)
        issued = cursor.fetchall()

        if not issued:
            print("\n📭 No books are currently issued.")
        else:
            print(f"\n{'Issue ID':<10} {'Book Title':<35} {'Student':<20} {'Issue Date':<12}")
            print("-" * 80)

            for record in issued:
                issue_id, title, student, issue_date = record
                title_display = title[:32] + "..." if len(title) > 35 else title
                student_display = student[:17] + "..." if len(student) > 20 else student
                print(f"{issue_id:<10} {title_display:<35} {student_display:<20} {issue_date}")

            print(f"\nTotal issued books: {len(issued)}")

        # Log the action
        log_action("Viewed issued books")

        # Clean up
        cursor.close()
        connection.close()

    except Error as e:
        print(f"\n❌ Database error: {e}")


# ============================================
# FUNCTION 8: VIEW LOG FILE
# ============================================

def view_logs():
    """
    Displays the last 20 entries from the action log file.
    """
    print("\n" + "=" * 50)
    print("📜 RECENT ACTIVITY LOG")
    print("=" * 50)

    try:
        # Get log file path
        logs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
        log_file = os.path.join(logs_dir, 'actions.txt')

        # Check if log file exists
        if not os.path.exists(log_file):
            print("\n📭 No log file found. No actions have been logged yet.")
            return

        # Read log file
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if not lines:
            print("\n📭 Log file is empty.")
            return

        # Display last 20 entries
        print(f"\nShowing last {min(20, len(lines))} entries:\n")
        for line in lines[-20:]:
            print(line.strip())

        print(f"\nTotal log entries: {len(lines)}")

    except Exception as e:
        print(f"\n❌ Error reading log file: {e}")
