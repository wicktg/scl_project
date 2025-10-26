"""
============================================
DATABASE CONNECTION MODULE
Class 12 Computer Science Project
============================================
This module handles all MySQL database connections
for the Library Management System.
"""

import mysql.connector
from mysql.connector import Error

# ============================================
# DATABASE CONFIGURATION
# Modify these values according to your MySQL setup
# ============================================
DB_CONFIG = {
    'host': 'localhost',        # MySQL server address (usually localhost)
    'user': 'root',             # Your MySQL username
    'password': '',             # Your MySQL password (set your own)
    'database': 'library_db'    # Database name
}


def get_connection():
    """
    Creates and returns a connection to the MySQL database.

    Returns:
        connection: MySQL connection object if successful, None otherwise

    Usage:
        conn = get_connection()
        if conn:
            # Use connection
            conn.close()
    """
    try:
        # Attempt to connect to MySQL database
        connection = mysql.connector.connect(**DB_CONFIG)

        # Check if connection was successful
        if connection.is_connected():
            return connection

    except Error as e:
        # Handle any connection errors
        print(f"\n❌ Error connecting to MySQL database: {e}")
        print("\n💡 Troubleshooting Tips:")
        print("   1. Make sure MySQL server is running")
        print("   2. Check your username and password in db_connect.py")
        print("   3. Ensure the database 'library_db' exists")
        print("   4. Run the library.sql file to create the database\n")
        return None


def test_connection():
    """
    Tests the database connection and displays MySQL information.
    Useful for verifying setup during installation.

    Returns:
        bool: True if connection successful, False otherwise
    """
    try:
        connection = get_connection()

        if connection and connection.is_connected():
            # Get database information
            db_info = connection.get_server_info()
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            database_name = cursor.fetchone()

            # Display success message
            print("\n✅ Successfully connected to MySQL Database")
            print(f"   MySQL Server version: {db_info}")
            print(f"   Connected to database: {database_name[0]}\n")

            # Clean up
            cursor.close()
            connection.close()
            return True
        else:
            return False

    except Error as e:
        print(f"\n❌ Connection test failed: {e}\n")
        return False


def execute_query(query, params=None, fetch=False):
    """
    Executes a SQL query and returns results (if any).

    Parameters:
        query (str): SQL query to execute
        params (tuple): Optional parameters for parameterized queries
        fetch (bool): Whether to fetch and return results

    Returns:
        list: Query results if fetch=True, None otherwise

    Usage:
        # Insert query
        execute_query("INSERT INTO books VALUES (%s, %s)", (1, 'Book'))

        # Select query
        results = execute_query("SELECT * FROM books", fetch=True)
    """
    connection = get_connection()

    if not connection:
        return None

    try:
        cursor = connection.cursor()

        # Execute query with or without parameters
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        # Fetch results if requested
        if fetch:
            results = cursor.fetchall()
            cursor.close()
            connection.close()
            return results
        else:
            # Commit changes for INSERT/UPDATE/DELETE queries
            connection.commit()
            cursor.close()
            connection.close()
            return None

    except Error as e:
        print(f"\n❌ Database query error: {e}\n")
        connection.close()
        return None


# ============================================
# TEST CODE (runs only when file is executed directly)
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DATABASE CONNECTION TEST")
    print("=" * 50)
    test_connection()
