/**
 * ============================================
 * LIBRARY MANAGEMENT SYSTEM - FRONTEND LOGIC
 * Connects to Vercel Serverless API
 * ============================================
 */

// API Base URL (change this when deployed to Vercel)
const API_BASE_URL = window.location.hostname === 'localhost'
    ? 'http://localhost:5000'
    : window.location.origin;

// ============================================
// UTILITY FUNCTIONS
// ============================================

function showError(message) {
    alert(`[!] Error: ${message}`);
}

function showSuccess(message) {
    alert(`[+] Success: ${message}`);
}

async function fetchAPI(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'API request failed');
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ============================================
// LOAD STATISTICS
// ============================================

async function loadStats() {
    try {
        const data = await fetchAPI('/api/stats');

        document.querySelector('.stat-card:nth-child(1) .stat-value').textContent = data.total_books;
        document.querySelector('.stat-card:nth-child(2) .stat-value').textContent = data.available;
        document.querySelector('.stat-card:nth-child(3) .stat-value').textContent = data.issued;
        document.querySelector('.stat-card:nth-child(4) .stat-value').textContent = data.active_students;
    } catch (error) {
        showError('Failed to load statistics');
    }
}

// ============================================
// LOAD ALL BOOKS
// ============================================

async function loadBooks() {
    try {
        const data = await fetchAPI('/api/books');
        const tbody = document.querySelector('#books table tbody');
        tbody.innerHTML = '';

        if (data.books.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No books found</td></tr>';
            return;
        }

        data.books.forEach(book => {
            const row = document.createElement('tr');

            let badge = 'badge-success';
            if (book.quantity === 0) badge = 'badge-danger';
            else if (book.quantity <= 2) badge = 'badge-warning';

            row.innerHTML = `
                <td>${book.id}</td>
                <td>${book.title}</td>
                <td>${book.author}</td>
                <td>${book.genre}</td>
                <td><span class="badge ${badge}">${book.quantity}</span></td>
                <td>
                    <button class="btn-icon" onclick="deleteBook(${book.id}, '${book.title}')" title="Delete">Delete</button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        showError('Failed to load books');
    }
}

// ============================================
// SEARCH BOOKS
// ============================================

async function searchBooks() {
    const searchInput = document.querySelector('.search-input');
    const searchTerm = searchInput.value.trim();

    if (!searchTerm) {
        loadBooks(); // Reload all books if search is empty
        return;
    }

    try {
        const data = await fetchAPI(`/api/books/search?type=title&term=${encodeURIComponent(searchTerm)}`);
        const tbody = document.querySelector('#books table tbody');
        tbody.innerHTML = '';

        if (data.books.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No books found</td></tr>';
            return;
        }

        data.books.forEach(book => {
            const row = document.createElement('tr');

            let badge = 'badge-success';
            if (book.quantity === 0) badge = 'badge-danger';
            else if (book.quantity <= 2) badge = 'badge-warning';

            row.innerHTML = `
                <td>${book.id}</td>
                <td>${book.title}</td>
                <td>${book.author}</td>
                <td>${book.genre}</td>
                <td><span class="badge ${badge}">${book.quantity}</span></td>
                <td>
                    <button class="btn-icon" onclick="deleteBook(${book.id}, '${book.title}')" title="Delete">Delete</button>
                </td>
            `;
            tbody.appendChild(row);
        });

        showSuccess(`Found ${data.count} book(s)`);
    } catch (error) {
        showError('Search failed');
    }
}

// ============================================
// ADD BOOK
// ============================================

async function addBook(event) {
    event.preventDefault();

    const title = document.getElementById('book-title').value;
    const author = document.getElementById('book-author').value;
    const genre = document.getElementById('book-genre').value;
    const quantity = parseInt(document.getElementById('book-quantity').value);

    try {
        const data = await fetchAPI('/api/books', {
            method: 'POST',
            body: JSON.stringify({ title, author, genre, quantity })
        });

        showSuccess(`Book "${title}" added successfully! (ID: ${data.book_id})`);
        event.target.reset();

        // Reload books if on books page
        if (document.getElementById('books').classList.contains('active')) {
            loadBooks();
        }
    } catch (error) {
        showError(error.message);
    }
}

// ============================================
// DELETE BOOK
// ============================================

async function deleteBook(bookId, bookTitle) {
    if (!confirm(`Are you sure you want to delete "${bookTitle}"?`)) {
        return;
    }

    try {
        await fetchAPI(`/api/books/${bookId}`, {
            method: 'DELETE'
        });

        showSuccess(`Book "${bookTitle}" deleted successfully!`);
        loadBooks();
    } catch (error) {
        showError(error.message);
    }
}

// ============================================
// LOAD ISSUED BOOKS
// ============================================

async function loadIssuedBooks() {
    try {
        const data = await fetchAPI('/api/issues');
        const tbody = document.querySelector('#issue .issued-section table tbody');
        tbody.innerHTML = '';

        if (data.issues.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center;">No books currently issued</td></tr>';
            return;
        }

        data.issues.forEach(issue => {
            const row = document.createElement('tr');

            let daysBadge = 'badge-info';
            if (issue.days_borrowed > 14) daysBadge = 'badge-warning';
            if (issue.days_borrowed > 30) daysBadge = 'badge-danger';

            row.innerHTML = `
                <td>${issue.issue_id}</td>
                <td>${issue.title}</td>
                <td>${issue.student_name}</td>
                <td>${issue.issue_date}</td>
                <td><span class="badge ${daysBadge}">${issue.days_borrowed}</span></td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        showError('Failed to load issued books');
    }
}

// ============================================
// ISSUE BOOK
// ============================================

async function issueBook(event) {
    event.preventDefault();

    const bookId = parseInt(document.getElementById('issue-book-id').value);
    const studentName = document.getElementById('student-name').value;

    try {
        const data = await fetchAPI('/api/issues', {
            method: 'POST',
            body: JSON.stringify({ book_id: bookId, student_name: studentName })
        });

        showSuccess(`Book "${data.book_title}" issued to ${studentName}!`);
        event.target.reset();
        loadIssuedBooks();
        loadStats();
    } catch (error) {
        showError(error.message);
    }
}

// ============================================
// RETURN BOOK
// ============================================

async function returnBook(event) {
    event.preventDefault();

    const issueId = parseInt(document.getElementById('return-issue-id').value);

    try {
        const data = await fetchAPI(`/api/issues/${issueId}/return`, {
            method: 'PUT'
        });

        showSuccess(`Book "${data.book_title}" returned! Days borrowed: ${data.days_borrowed}`);
        event.target.reset();
        loadIssuedBooks();
        loadStats();
    } catch (error) {
        showError(error.message);
    }
}

// ============================================
// NAVIGATION
// ============================================

function setupNavigation() {
    const navButtons = document.querySelectorAll('.nav-btn');
    const contentSections = document.querySelectorAll('.content-section');

    navButtons.forEach(button => {
        button.addEventListener('click', () => {
            const targetSection = button.getAttribute('data-section');

            // Remove active class
            navButtons.forEach(btn => btn.classList.remove('active'));
            contentSections.forEach(section => section.classList.remove('active'));

            // Add active class
            button.classList.add('active');
            document.getElementById(targetSection).classList.add('active');

            // Load data for the section
            if (targetSection === 'dashboard') {
                loadStats();
            } else if (targetSection === 'books') {
                loadBooks();
            } else if (targetSection === 'issue') {
                loadIssuedBooks();
            }
        });
    });
}

// ============================================
// INITIALIZE APP
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    // Setup navigation
    setupNavigation();

    // Load initial data
    loadStats();

    // Setup event listeners
    document.querySelector('.btn-search').addEventListener('click', searchBooks);
    document.querySelector('.search-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') searchBooks();
    });

    // Form submissions
    document.querySelector('#add-book form').addEventListener('submit', addBook);
    document.querySelector('#issue .form-card:nth-child(1) form').addEventListener('submit', issueBook);
    document.querySelector('#issue .form-card:nth-child(2) form').addEventListener('submit', returnBook);

    // Set today's date
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('issue-date').value = today;
    document.getElementById('return-date').value = today;

    console.log('[+] Library Management System initialized!');
});

