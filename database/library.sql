-- ============================================
-- LIBRARY MANAGEMENT SYSTEM - DATABASE SCHEMA
-- Class 12 Computer Science Project
-- ============================================

-- Drop database if exists (for clean installation)
DROP DATABASE IF EXISTS library_db;

-- Create the main database
CREATE DATABASE library_db;

-- Use the database
USE library_db;

-- ============================================
-- TABLE 1: BOOKS
-- Stores information about all books in library
-- ============================================
CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,          -- Unique book ID (auto-generated)
    title VARCHAR(200) NOT NULL,                 -- Book title
    author VARCHAR(100) NOT NULL,                -- Author name
    genre VARCHAR(50) NOT NULL,                  -- Book genre/category
    quantity INT NOT NULL DEFAULT 0,             -- Available copies
    CHECK (quantity >= 0)                        -- Ensure quantity is never negative
);

-- ============================================
-- TABLE 2: ISSUED BOOKS
-- Tracks all book issue/return transactions
-- ============================================
CREATE TABLE issued_books (
    issue_id INT PRIMARY KEY AUTO_INCREMENT,     -- Unique issue ID
    book_id INT NOT NULL,                        -- Reference to books table
    student_name VARCHAR(100) NOT NULL,          -- Name of student who borrowed
    issue_date DATE NOT NULL,                    -- Date book was issued
    return_date DATE DEFAULT NULL,               -- Date book was returned (NULL if not returned)
    FOREIGN KEY (book_id) REFERENCES books(id)   -- Link to books table
    ON DELETE CASCADE                            -- If book deleted, remove its issue records
);

-- ============================================
-- INSERT SAMPLE DATA (for testing/demo)
-- ============================================

-- Sample Books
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

-- Sample Issued Books (some returned, some still issued)
INSERT INTO issued_books (book_id, student_name, issue_date, return_date) VALUES
(1, 'Rahul Sharma', '2025-01-15', '2025-01-29'),
(2, 'Priya Patel', '2025-02-01', NULL),
(4, 'Amit Kumar', '2025-02-10', '2025-02-24'),
(6, 'Sneha Singh', '2025-02-15', NULL);

-- ============================================
-- VERIFICATION QUERIES (for testing)
-- ============================================

-- View all books
-- SELECT * FROM books;

-- View all issued books
-- SELECT * FROM issued_books;

-- View currently issued books (not yet returned)
-- SELECT ib.issue_id, b.title, ib.student_name, ib.issue_date
-- FROM issued_books ib
-- JOIN books b ON ib.book_id = b.id
-- WHERE ib.return_date IS NULL;
