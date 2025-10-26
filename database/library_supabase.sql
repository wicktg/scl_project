-- ============================================
-- LIBRARY MANAGEMENT SYSTEM - SUPABASE (POSTGRES) SCHEMA
-- Use this script inside the Supabase SQL editor or psql
-- ============================================

-- Drop tables if they already exist
DROP TABLE IF EXISTS issued_books;
DROP TABLE IF EXISTS books;

-- ============================================
-- TABLE 1: BOOKS
-- ============================================
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    genre VARCHAR(50) NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0 CHECK (quantity >= 0)
);

-- ============================================
-- TABLE 2: ISSUED BOOKS
-- ============================================
CREATE TABLE issued_books (
    issue_id SERIAL PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
    student_name VARCHAR(100) NOT NULL,
    issue_date DATE NOT NULL,
    return_date DATE DEFAULT NULL
);

-- ============================================
-- SAMPLE DATA
-- ============================================
INSERT INTO books (title, author, genre, quantity) VALUES
('To Kill a Mockingbird', 'Harper Lee', 'Fiction', 5),
('1984', 'George Orwell', 'Science Fiction', 3),
('The Great Gatsby', 'F. Scott Fitzgerald', 'Classic', 4),
('Harry Potter and the Philosopher''s Stone', 'J.K. Rowling', 'Fantasy', 6),
('The Alchemist', 'Paulo Coelho', 'Fiction', 4),
('Python Programming', 'John Zelle', 'Technology', 8),
('Data Structures with C++', 'Seymour Lipschutz', 'Technology', 5),
('Pride and Prejudice', 'Jane Austen', 'Romance', 3),
('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 4),
('Clean Code', 'Robert C. Martin', 'Technology', 6);

INSERT INTO issued_books (book_id, student_name, issue_date, return_date) VALUES
(1, 'Rahul Sharma', '2025-01-15', '2025-01-29'),
(2, 'Priya Patel', '2025-02-01', NULL),
(4, 'Amit Kumar', '2025-02-10', '2025-02-24'),
(6, 'Sneha Singh', '2025-02-15', NULL);
