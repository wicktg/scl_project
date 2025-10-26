"""
============================================
VERCEL SERVERLESS API - BOOKS ENDPOINT
Library Management System
============================================
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import psycopg
from psycopg.rows import dict_row

app = Flask(__name__)
CORS(app)

# ============================================
# DATABASE CONFIGURATION (Use Environment Variables for Vercel)
# ============================================
def get_db_config():
    """Get database configuration from environment variables"""
    return {
        'host': os.environ.get('DB_HOST', 'localhost'),
        'user': os.environ.get('DB_USER', 'root'),
        'password': os.environ.get('DB_PASSWORD', ''),
        'database': os.environ.get('DB_NAME', 'library_db'),
        'port': int(os.environ.get('DB_PORT', 5432)),
        'sslmode': os.environ.get('DB_SSLMODE', 'require'),
        'connect_timeout': int(os.environ.get('DB_CONNECT_TIMEOUT', 10))
    }


def get_connection():
    """Create database connection"""
    try:
        config = get_db_config()
        connection = psycopg.connect(
            host=config['host'],
            user=config['user'],
            password=config['password'],
            dbname=config['database'],
            port=config['port'],
            sslmode=config['sslmode'],
            connect_timeout=config['connect_timeout']
        )
        return connection
    except psycopg.Error as e:
        print(f"Database connection error: {e}")
        return None


# ============================================
# API ENDPOINTS
# ============================================

@app.route('/api/books', methods=['GET'])
def get_books():
    """Get all books"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("SELECT id, title, author, genre, quantity FROM books ORDER BY id")
            books = cursor.fetchall()
        connection.close()

        return jsonify({'books': books, 'count': len(books)}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books/search', methods=['GET'])
def search_books():
    """Search books by title, author, or genre"""
    try:
        search_type = request.args.get('type', 'title')  # title, author, genre
        search_term = request.args.get('term', '')

        if not search_term:
            return jsonify({'error': 'Search term required'}), 400

        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        column_map = {
            'title': 'title',
            'author': 'author',
            'genre': 'genre'
        }
        column = column_map.get(search_type)
        if not column:
            return jsonify({'error': 'Invalid search type'}), 400

        with connection.cursor(row_factory=dict_row) as cursor:
            query = f"SELECT id, title, author, genre, quantity FROM books WHERE {column} ILIKE %s ORDER BY id"
            cursor.execute(query, (f"%{search_term}%",))
            books = cursor.fetchall()
        connection.close()

        return jsonify({'books': books, 'count': len(books)}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books', methods=['POST'])
def add_book():
    """Add a new book"""
    try:
        data = request.get_json()

        # Validate input
        required_fields = ['title', 'author', 'genre', 'quantity']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400

        if data['quantity'] < 0:
            return jsonify({'error': 'Quantity cannot be negative'}), 400

        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            query = """
                INSERT INTO books (title, author, genre, quantity)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """
            values = (data['title'], data['author'], data['genre'], data['quantity'])
            cursor.execute(query, values)
            book_id = cursor.fetchone()['id']
            connection.commit()
        connection.close()

        return jsonify({
            'message': 'Book added successfully',
            'book_id': book_id
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    """Delete a book"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            # Check if book exists
            cursor.execute("SELECT title FROM books WHERE id = %s", (book_id,))
            book = cursor.fetchone()

            if not book:
                return jsonify({'error': 'Book not found'}), 404

            # Delete the book
            cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
            connection.commit()
        connection.close()

        return jsonify({'message': 'Book deleted successfully'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get library statistics"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            # Total books
            cursor.execute("SELECT COUNT(*) AS total FROM books")
            total_books = cursor.fetchone()['total']

            # Total available (sum of quantities)
            cursor.execute("SELECT COALESCE(SUM(quantity), 0) AS available FROM books")
            available = cursor.fetchone()['available']

            # Currently issued
            cursor.execute("SELECT COUNT(*) AS issued FROM issued_books WHERE return_date IS NULL")
            issued = cursor.fetchone()['issued']

            # Active students
            cursor.execute("""
                SELECT COUNT(DISTINCT student_name) AS students
                FROM issued_books
                WHERE return_date IS NULL
            """)
            students = cursor.fetchone()['students']
        connection.close()

        return jsonify({
            'total_books': total_books,
            'available': available,
            'issued': issued,
            'active_students': students
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================
# VERCEL SERVERLESS HANDLER
# ============================================
def handler(request):
    """Vercel serverless function handler"""
    with app.request_context(request.environ):
        return app.full_dispatch_request()


# For local testing
if __name__ == '__main__':
    app.run(debug=True, port=5000)
