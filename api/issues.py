"""
============================================
VERCEL SERVERLESS API - ISSUES ENDPOINT
Library Management System
============================================
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import psycopg
from psycopg.rows import dict_row
from datetime import date

app = Flask(__name__)
CORS(app)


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
# ISSUE/RETURN ENDPOINTS
# ============================================

@app.route('/api/issues', methods=['GET'])
def get_issued_books():
    """Get all currently issued books (not returned)"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            query = """
                SELECT
                    ib.issue_id,
                    ib.book_id,
                    b.title,
                    ib.student_name,
                    ib.issue_date,
                    EXTRACT(DAY FROM (CURRENT_DATE - ib.issue_date)) AS days_borrowed
                FROM issued_books ib
                JOIN books b ON ib.book_id = b.id
                WHERE ib.return_date IS NULL
                ORDER BY ib.issue_date DESC
            """

            cursor.execute(query)
            issues = cursor.fetchall()

        # Convert date objects to strings
        for issue in issues:
            if isinstance(issue['issue_date'], date):
                issue['issue_date'] = issue['issue_date'].isoformat()

        connection.close()

        return jsonify({'issues': issues, 'count': len(issues)}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/issues', methods=['POST'])
def issue_book():
    """Issue a book to a student"""
    try:
        data = request.get_json()

        # Validate input
        if 'book_id' not in data or 'student_name' not in data:
            return jsonify({'error': 'Missing required fields'}), 400

        book_id = data['book_id']
        student_name = data['student_name']

        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            # Check if book exists and has available copies
            cursor.execute("SELECT title, quantity FROM books WHERE id = %s", (book_id,))
            book = cursor.fetchone()

            if not book:
                return jsonify({'error': 'Book not found'}), 404

            if book['quantity'] <= 0:
                return jsonify({'error': f"Book '{book['title']}' is out of stock"}), 400

            # Issue the book
            issue_date = date.today()

            cursor.execute("""
                INSERT INTO issued_books (book_id, student_name, issue_date)
                VALUES (%s, %s, %s)
                RETURNING issue_id
            """, (book_id, student_name, issue_date))
            issue_id = cursor.fetchone()['issue_id']

            # Decrease quantity
            cursor.execute("""
                UPDATE books SET quantity = quantity - 1 WHERE id = %s
            """, (book_id,))

            connection.commit()
        connection.close()

        return jsonify({
            'message': 'Book issued successfully',
            'issue_id': issue_id,
            'book_title': book['title'],
            'student_name': student_name,
            'issue_date': issue_date.isoformat()
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/issues/<int:issue_id>/return', methods=['PUT'])
def return_book(issue_id):
    """Return a book"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            # Check if issue record exists and book is not yet returned
            cursor.execute("""
                SELECT ib.book_id, b.title, ib.student_name, ib.issue_date, ib.return_date
                FROM issued_books ib
                JOIN books b ON ib.book_id = b.id
                WHERE ib.issue_id = %s
            """, (issue_id,))

            record = cursor.fetchone()

            if not record:
                return jsonify({'error': 'Issue record not found'}), 404

            if record['return_date'] is not None:
                return jsonify({'error': 'Book already returned'}), 400

            # Process return
            return_date = date.today()

            cursor.execute("""
                UPDATE issued_books SET return_date = %s WHERE issue_id = %s
            """, (return_date, issue_id))

            cursor.execute("""
                UPDATE books SET quantity = quantity + 1 WHERE id = %s
            """, (record['book_id'],))

            connection.commit()

        # Calculate days borrowed
        days_borrowed = (return_date - record['issue_date']).days
        connection.close()

        return jsonify({
            'message': 'Book returned successfully',
            'book_title': record['title'],
            'student_name': record['student_name'],
            'issue_date': record['issue_date'].isoformat(),
            'return_date': return_date.isoformat(),
            'days_borrowed': days_borrowed
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/issues/history', methods=['GET'])
def get_issue_history():
    """Get complete issue history including returned books"""
    try:
        connection = get_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500

        with connection.cursor(row_factory=dict_row) as cursor:
            query = """
                SELECT
                    ib.issue_id,
                    ib.book_id,
                    b.title,
                    ib.student_name,
                    ib.issue_date,
                    ib.return_date,
                    CASE
                        WHEN ib.return_date IS NULL
                        THEN EXTRACT(DAY FROM (CURRENT_DATE - ib.issue_date))
                        ELSE EXTRACT(DAY FROM (ib.return_date - ib.issue_date))
                    END AS days_borrowed,
                    CASE
                        WHEN ib.return_date IS NULL THEN 'Issued'
                        ELSE 'Returned'
                    END AS status
                FROM issued_books ib
                JOIN books b ON ib.book_id = b.id
                ORDER BY ib.issue_date DESC
                LIMIT 50
            """

            cursor.execute(query)
            history = cursor.fetchall()

        # Convert date objects to strings
        for record in history:
            if isinstance(record['issue_date'], date):
                record['issue_date'] = record['issue_date'].isoformat()
            if record['return_date'] and isinstance(record['return_date'], date):
                record['return_date'] = record['return_date'].isoformat()

        connection.close()

        return jsonify({'history': history, 'count': len(history)}), 200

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
    app.run(debug=True, port=5001)
