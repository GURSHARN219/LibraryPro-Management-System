"""
Database manager for the Library Management System using SQLite.
"""

import sqlite3
import hashlib
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import json


class DatabaseManager:
    """Manages SQLite database operations for the library system"""

    def __init__(self, db_path: str = "data/library.db"):
        self.db_path = db_path
        # Ensure data directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()

    def init_database(self):
        """Initialize database tables"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Users table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    user_type TEXT DEFAULT 'Student',
                    registration_date TEXT NOT NULL,
                    is_active INTEGER DEFAULT 1
                )
            """
            )

            # Books table with PDF support
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT UNIQUE NOT NULL,
                    author TEXT DEFAULT 'Unknown',
                    isbn TEXT,
                    category TEXT DEFAULT 'General',
                    publication_year INTEGER,
                    description TEXT,
                    file_path TEXT,
                    file_size INTEGER,
                    status TEXT DEFAULT 'Available',
                    borrower_id INTEGER,
                    borrowed_date TEXT,
                    due_date TEXT,
                    created_date TEXT NOT NULL,
                    FOREIGN KEY (borrower_id) REFERENCES users (id)
                )
            """
            )

            # Borrow history table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS borrow_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    user_id INTEGER NOT NULL,
                    borrowed_date TEXT NOT NULL,
                    returned_date TEXT,
                    FOREIGN KEY (book_id) REFERENCES books (id),
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """
            )

            conn.commit()

            # Create default admin user if no users exist
            cursor.execute("SELECT COUNT(*) FROM users")
            if cursor.fetchone()[0] == 0:
                self.create_user("admin", "admin@library.com", "admin123", "Admin")

    def hash_password(self, password: str) -> str:
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def create_user(
        self, username: str, email: str, password: str, user_type: str = "Student"
    ) -> bool:
        """Create a new user"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                password_hash = self.hash_password(password)
                registration_date = datetime.now().isoformat()

                cursor.execute(
                    """
                    INSERT INTO users (username, email, password_hash, user_type, registration_date)
                    VALUES (?, ?, ?, ?, ?)
                """,
                    (username, email, password_hash, user_type, registration_date),
                )

                conn.commit()
                return True
        except sqlite3.IntegrityError:
            return False

    def authenticate_user(self, email: str, password: str) -> Optional[Dict]:
        """Authenticate user with email and password"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            password_hash = self.hash_password(password)

            cursor.execute(
                """
                SELECT id, username, email, user_type, registration_date
                FROM users
                WHERE email = ? AND password_hash = ? AND is_active = 1
            """,
                (email, password_hash),
            )

            result = cursor.fetchone()
            if result:
                return {
                    "id": result[0],
                    "username": result[1],
                    "email": result[2],
                    "user_type": result[3],
                    "registration_date": result[4],
                }
            return None

    def get_user_by_id(self, user_id: int) -> Optional[Dict]:
        """Get user by ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, username, email, user_type, registration_date
                FROM users
                WHERE id = ? AND is_active = 1
            """,
                (user_id,),
            )

            result = cursor.fetchone()
            if result:
                return {
                    "id": result[0],
                    "username": result[1],
                    "email": result[2],
                    "user_type": result[3],
                    "registration_date": result[4],
                }
            return None

    def add_book(
        self,
        title: str,
        author: str = "Unknown",
        isbn: str = "",
        category: str = "General",
        publication_year: int = None,
        description: str = "",
        file_path: str = "",
        file_size: int = 0,
    ) -> bool:
        """Add a new book to the library"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                created_date = datetime.now().isoformat()

                cursor.execute(
                    """
                    INSERT INTO books (title, author, isbn, category, publication_year, 
                                     description, file_path, file_size, created_date)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                    (
                        title.title(),
                        author,
                        isbn,
                        category,
                        publication_year,
                        description,
                        file_path,
                        file_size,
                        created_date,
                    ),
                )

                conn.commit()
                return True
        except sqlite3.IntegrityError:
            return False

    def get_all_books(self) -> List[Dict]:
        """Get all books from the library"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT b.id, b.title, b.author, b.isbn, b.category, b.publication_year,
                       b.description, b.file_path, b.file_size, b.status, u.username as borrower, 
                       b.borrowed_date, b.due_date
                FROM books b
                LEFT JOIN users u ON b.borrower_id = u.id
                ORDER BY b.title
            """
            )

            books = []
            for row in cursor.fetchall():
                books.append(
                    {
                        "id": row[0],
                        "title": row[1],
                        "author": row[2],
                        "isbn": row[3],
                        "category": row[4],
                        "publication_year": row[5],
                        "description": row[6],
                        "file_path": row[7],
                        "file_size": row[8],
                        "status": row[9],
                        "borrower": row[10],
                        "borrowed_date": row[11],
                        "due_date": row[12],
                    }
                )
            return books

    def get_available_books(self) -> List[Dict]:
        """Get all available books"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, title, author, category, description
                FROM books
                WHERE status = 'Available'
                ORDER BY title
            """
            )

            books = []
            for row in cursor.fetchall():
                books.append(
                    {
                        "id": row[0],
                        "title": row[1],
                        "author": row[2],
                        "category": row[3],
                        "description": row[4],
                    }
                )
            return books

    def search_books(self, query: str, search_by: str = "title") -> List[Dict]:
        """Search books by various criteria"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            query_pattern = f"%{query.lower()}%"

            base_query = """
                SELECT b.id, b.title, b.author, b.category, b.file_path, b.file_size, 
                       b.status, u.username as borrower
                FROM books b
                LEFT JOIN users u ON b.borrower_id = u.id
            """

            if search_by == "title":
                cursor.execute(
                    base_query + "WHERE LOWER(b.title) LIKE ? ORDER BY b.title",
                    (query_pattern,),
                )
            elif search_by == "author":
                cursor.execute(
                    base_query + "WHERE LOWER(b.author) LIKE ? ORDER BY b.title",
                    (query_pattern,),
                )
            elif search_by == "category":
                cursor.execute(
                    base_query + "WHERE LOWER(b.category) LIKE ? ORDER BY b.title",
                    (query_pattern,),
                )

            books = []
            for row in cursor.fetchall():
                books.append(
                    {
                        "id": row[0],
                        "title": row[1],
                        "author": row[2],
                        "category": row[3],
                        "file_path": row[4],
                        "file_size": row[5],
                        "status": row[6],
                        "borrower": row[7],
                    }
                )
            return books

    def borrow_book(
        self, book_id: int, user_id: int, days: int = 14
    ) -> Tuple[bool, str]:
        """Borrow a book"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Check if book is available
                cursor.execute(
                    "SELECT title, status FROM books WHERE id = ?", (book_id,)
                )
                result = cursor.fetchone()

                if not result:
                    return False, "Book not found."

                title, status = result
                if status != "Available":
                    return False, f"Book '{title}' is currently borrowed."

                # Update book status
                borrowed_date = datetime.now()
                due_date = borrowed_date + timedelta(days=days)

                cursor.execute(
                    """
                    UPDATE books 
                    SET status = 'Borrowed', borrower_id = ?, borrowed_date = ?, due_date = ?
                    WHERE id = ?
                """,
                    (user_id, borrowed_date.isoformat(), due_date.isoformat(), book_id),
                )

                # Add to borrow history
                cursor.execute(
                    """
                    INSERT INTO borrow_history (book_id, user_id, borrowed_date)
                    VALUES (?, ?, ?)
                """,
                    (book_id, user_id, borrowed_date.isoformat()),
                )

                conn.commit()
                return (
                    True,
                    f"Book '{title}' borrowed successfully. Due date: {due_date.strftime('%Y-%m-%d')}",
                )

        except Exception as e:
            return False, f"Error borrowing book: {str(e)}"

    def return_book(self, book_id: int, user_id: int) -> Tuple[bool, str]:
        """Return a borrowed book"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Check if book is borrowed by this user
                cursor.execute(
                    """
                    SELECT title, status, borrower_id FROM books WHERE id = ?
                """,
                    (book_id,),
                )
                result = cursor.fetchone()

                if not result:
                    return False, "Book not found."

                title, status, borrower_id = result
                if status == "Available":
                    return False, f"Book '{title}' is not currently borrowed."

                if borrower_id != user_id:
                    return False, f"Book '{title}' was not borrowed by you."

                # Update book status
                cursor.execute(
                    """
                    UPDATE books 
                    SET status = 'Available', borrower_id = NULL, borrowed_date = NULL, due_date = NULL
                    WHERE id = ?
                """,
                    (book_id,),
                )

                # Update borrow history
                cursor.execute(
                    """
                    UPDATE borrow_history 
                    SET returned_date = ?
                    WHERE book_id = ? AND user_id = ? AND returned_date IS NULL
                """,
                    (datetime.now().isoformat(), book_id, user_id),
                )

                conn.commit()
                return True, f"Book '{title}' returned successfully."

        except Exception as e:
            return False, f"Error returning book: {str(e)}"

    def get_borrowed_books_by_user(self, user_id: int) -> List[Dict]:
        """Get books borrowed by a specific user"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT b.id, b.title, b.author, b.borrowed_date, b.due_date
                FROM books b
                WHERE b.borrower_id = ? AND b.status = 'Borrowed'
                ORDER BY b.due_date
            """,
                (user_id,),
            )

            books = []
            for row in cursor.fetchall():
                borrowed_date = datetime.fromisoformat(row[3]) if row[3] else None
                due_date = datetime.fromisoformat(row[4]) if row[4] else None
                is_overdue = due_date and due_date < datetime.now()

                books.append(
                    {
                        "id": row[0],
                        "title": row[1],
                        "author": row[2],
                        "borrowed_date": (
                            borrowed_date.strftime("%Y-%m-%d") if borrowed_date else ""
                        ),
                        "due_date": due_date.strftime("%Y-%m-%d") if due_date else "",
                        "is_overdue": is_overdue,
                    }
                )
            return books

    def get_overdue_books(self) -> List[Dict]:
        """Get all overdue books"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            today = datetime.now().isoformat()

            cursor.execute(
                """
                SELECT b.id, b.title, b.author, u.username, u.email, b.due_date
                FROM books b
                JOIN users u ON b.borrower_id = u.id
                WHERE b.status = 'Borrowed' AND b.due_date < ?
                ORDER BY b.due_date
            """,
                (today,),
            )

            books = []
            for row in cursor.fetchall():
                due_date = datetime.fromisoformat(row[5])
                days_overdue = (datetime.now() - due_date).days

                books.append(
                    {
                        "id": row[0],
                        "title": row[1],
                        "author": row[2],
                        "borrower": row[3],
                        "email": row[4],
                        "due_date": due_date.strftime("%Y-%m-%d"),
                        "days_overdue": days_overdue,
                    }
                )
            return books

    def get_library_statistics(self) -> Dict:
        """Get library statistics"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Total books
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]

            # Available books
            cursor.execute('SELECT COUNT(*) FROM books WHERE status = "Available"')
            available_books = cursor.fetchone()[0]

            # Borrowed books
            borrowed_books = total_books - available_books

            # Overdue books
            today = datetime.now().isoformat()
            cursor.execute(
                'SELECT COUNT(*) FROM books WHERE status = "Borrowed" AND due_date < ?',
                (today,),
            )
            overdue_books = cursor.fetchone()[0]

            # Total users
            cursor.execute("SELECT COUNT(*) FROM users WHERE is_active = 1")
            total_users = cursor.fetchone()[0]

            # Categories
            cursor.execute("SELECT COUNT(DISTINCT category) FROM books")
            categories = cursor.fetchone()[0]

            return {
                "total_books": total_books,
                "available_books": available_books,
                "borrowed_books": borrowed_books,
                "overdue_books": overdue_books,
                "total_users": total_users,
                "categories": categories,
            }

    def get_all_users(self) -> List[Dict]:
        """Get all active users (Admin only)"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, username, email, user_type, registration_date
                FROM users
                WHERE is_active = 1
                ORDER BY username
            """
            )

            users = []
            for row in cursor.fetchall():
                users.append(
                    {
                        "id": row[0],
                        "username": row[1],
                        "email": row[2],
                        "user_type": row[3],
                        "registration_date": row[4],
                    }
                )
            return users
