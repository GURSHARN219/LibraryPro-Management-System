"""
Core models for the Library Management System.
Contains Book, Library, User, and UserManager classes.
"""

from datetime import datetime, timedelta
import json
import os
from typing import Dict, List, Optional, Tuple


class Book:
    """Enhanced Book class with additional properties"""

    def __init__(
        self,
        title: str,
        author: str = "Unknown",
        isbn: str = "",
        category: str = "General",
        publication_year: int = None,
        description: str = "",
    ):
        self.title = title.title()
        self.author = author
        self.isbn = isbn
        self.category = category
        self.publication_year = publication_year
        self.description = description
        self.status = "Available"
        self.borrower = None
        self.borrowed_date = None
        self.due_date = None
        self.borrow_history = []

    def to_dict(self) -> dict:
        """Convert book object to dictionary for JSON serialization"""
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "category": self.category,
            "publication_year": self.publication_year,
            "description": self.description,
            "status": self.status,
            "borrower": self.borrower,
            "borrowed_date": (
                self.borrowed_date.isoformat() if self.borrowed_date else None
            ),
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "borrow_history": [
                {
                    "borrower": record["borrower"],
                    "borrowed_date": record["borrowed_date"].isoformat(),
                    "returned_date": (
                        record["returned_date"].isoformat()
                        if record["returned_date"]
                        else None
                    ),
                }
                for record in self.borrow_history
            ],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        """Create book object from dictionary"""
        book = cls(
            data["title"],
            data.get("author", "Unknown"),
            data.get("isbn", ""),
            data.get("category", "General"),
            data.get("publication_year"),
            data.get("description", ""),
        )
        book.status = data.get("status", "Available")
        book.borrower = data.get("borrower")
        book.borrowed_date = (
            datetime.fromisoformat(data["borrowed_date"])
            if data.get("borrowed_date")
            else None
        )
        book.due_date = (
            datetime.fromisoformat(data["due_date"]) if data.get("due_date") else None
        )

        # Reconstruct borrow history
        book.borrow_history = []
        for record in data.get("borrow_history", []):
            book.borrow_history.append(
                {
                    "borrower": record["borrower"],
                    "borrowed_date": datetime.fromisoformat(record["borrowed_date"]),
                    "returned_date": (
                        datetime.fromisoformat(record["returned_date"])
                        if record.get("returned_date")
                        else None
                    ),
                }
            )

        return book


class Library:
    """Enhanced Library class with data persistence and advanced features"""

    def __init__(self, data_file: str = "data/library_data.json"):
        self.books: Dict[str, Book] = {}
        self.data_file = data_file
        self.categories = set(
            [
                "General",
                "Fiction",
                "Non-Fiction",
                "Science",
                "History",
                "Biography",
                "Programming",
            ]
        )
        self.load_data()

    def add_book(self, book: Book) -> bool:
        """Add a new book to the library"""
        if book.title in self.books:
            return False
        self.books[book.title] = book
        self.categories.add(book.category)
        self.save_data()
        return True

    def remove_book(self, title: str) -> bool:
        """Remove a book from the library (only if available)"""
        title_key = self._find_book_key(title)
        if title_key and self.books[title_key].status == "Available":
            del self.books[title_key]
            self.save_data()
            return True
        return False

    def borrow_book(
        self, title: str, borrower: str, days: int = 14
    ) -> Tuple[bool, str]:
        """Borrow a book from the library"""
        book_key = self._find_book_key(title)
        if not book_key:
            return False, f"Book '{title}' not found in library."

        book = self.books[book_key]
        if book.status != "Available":
            return (
                False,
                f"Book '{book.title}' is currently borrowed by {book.borrower}.",
            )

        book.status = "Borrowed"
        book.borrower = borrower
        book.borrowed_date = datetime.now()
        book.due_date = book.borrowed_date + timedelta(days=days)

        self.save_data()
        return (
            True,
            f"Book '{book.title}' successfully borrowed by {borrower}. Due date: {book.due_date.strftime('%Y-%m-%d')}",
        )

    def return_book(self, title: str) -> Tuple[bool, str]:
        """Return a borrowed book to the library"""
        book_key = self._find_book_key(title)
        if not book_key:
            return False, f"Book '{title}' not found in library."

        book = self.books[book_key]
        if book.status == "Available":
            return False, f"Book '{book.title}' is not currently borrowed."

        # Add to borrow history
        book.borrow_history.append(
            {
                "borrower": book.borrower,
                "borrowed_date": book.borrowed_date,
                "returned_date": datetime.now(),
            }
        )

        book.status = "Available"
        book.borrower = None
        book.borrowed_date = None
        book.due_date = None

        self.save_data()
        return True, f"Book '{book.title}' successfully returned."

    def search_books(self, query: str, search_by: str = "title") -> List[Book]:
        """Search for books by various criteria"""
        results = []
        query = query.lower()

        for book in self.books.values():
            if search_by == "title" and query in book.title.lower():
                results.append(book)
            elif search_by == "author" and query in book.author.lower():
                results.append(book)
            elif search_by == "category" and query in book.category.lower():
                results.append(book)
            elif search_by == "isbn" and query in book.isbn.lower():
                results.append(book)

        return results

    def get_overdue_books(self) -> List[Book]:
        """Get all overdue books"""
        overdue = []
        today = datetime.now()

        for book in self.books.values():
            if book.status == "Borrowed" and book.due_date and book.due_date < today:
                overdue.append(book)

        return overdue

    def get_books_by_category(self, category: str) -> List[Book]:
        """Get books by category"""
        return [book for book in self.books.values() if book.category == category]

    def get_borrowed_books_by_user(self, username: str) -> List[Book]:
        """Get books borrowed by a specific user"""
        return [book for book in self.books.values() if book.borrower == username]

    def get_statistics(self) -> dict:
        """Get library statistics"""
        total_books = len(self.books)
        available_books = len(
            [b for b in self.books.values() if b.status == "Available"]
        )
        borrowed_books = total_books - available_books
        overdue_books = len(self.get_overdue_books())

        return {
            "total_books": total_books,
            "available_books": available_books,
            "borrowed_books": borrowed_books,
            "overdue_books": overdue_books,
            "categories": len(self.categories),
        }

    def _find_book_key(self, title: str) -> Optional[str]:
        """Find book key by title (case-insensitive)"""
        for book_title in self.books.keys():
            if book_title.lower() == title.lower():
                return book_title
        return None

    def load_data(self):
        """Load library data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    data = json.load(f)

                # Load books
                for title, book_data in data.get("books", {}).items():
                    self.books[title] = Book.from_dict(book_data)

                # Load categories
                self.categories.update(data.get("categories", []))

            except (json.JSONDecodeError, KeyError) as e:
                print(f"Error loading library data: {e}")
                self.books = {}

    def save_data(self):
        """Save library data to JSON file"""
        # Ensure data directory exists
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)

        data = {
            "books": {title: book.to_dict() for title, book in self.books.items()},
            "categories": list(self.categories),
        }

        try:
            with open(self.data_file, "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving library data: {e}")


class User:
    """User class for the library system"""

    def __init__(self, username: str, password: str, user_type: str = "Student"):
        self.username = username
        self.password = password
        self.user_type = user_type  # Student, Faculty, Admin
        self.registration_date = datetime.now()
        self.borrowed_books = []

    def to_dict(self) -> dict:
        """Convert user object to dictionary"""
        return {
            "username": self.username,
            "password": self.password,
            "user_type": self.user_type,
            "registration_date": self.registration_date.isoformat(),
            "borrowed_books": self.borrowed_books,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """Create user object from dictionary"""
        user = cls(data["username"], data["password"], data.get("user_type", "Student"))
        user.registration_date = datetime.fromisoformat(
            data.get("registration_date", datetime.now().isoformat())
        )
        user.borrowed_books = data.get("borrowed_books", [])
        return user


class UserManager:
    """User management system"""

    def __init__(self, data_file: str = "data/users_data.json"):
        self.users: Dict[str, User] = {}
        self.data_file = data_file
        self.current_user = None
        self.load_data()

    def register_user(
        self, username: str, password: str, user_type: str = "Student"
    ) -> bool:
        """Register a new user"""
        if username in self.users:
            return False

        self.users[username] = User(username, password, user_type)
        self.save_data()
        return True

    def login(self, username: str, password: str) -> bool:
        """Login user"""
        if username in self.users and self.users[username].password == password:
            self.current_user = self.users[username]
            return True
        return False

    def logout(self):
        """Logout current user"""
        self.current_user = None

    def get_all_users(self) -> List[User]:
        """Get all users (Admin only)"""
        return list(self.users.values())

    def delete_user(self, username: str) -> bool:
        """Delete a user (Admin only)"""
        if username in self.users and username != "admin":
            del self.users[username]
            self.save_data()
            return True
        return False

    def is_admin(self) -> bool:
        """Check if current user is admin"""
        return self.current_user and self.current_user.user_type == "Admin"

    def load_data(self):
        """Load user data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    data = json.load(f)

                for username, user_data in data.items():
                    self.users[username] = User.from_dict(user_data)

            except (json.JSONDecodeError, KeyError) as e:
                print(f"Error loading user data: {e}")
                self.users = {}

        # Create default admin user if no users exist
        if not self.users:
            self.users["admin"] = User("admin", "admin123", "Admin")
            self.save_data()

    def save_data(self):
        """Save user data to JSON file"""
        # Ensure data directory exists
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)

        data = {username: user.to_dict() for username, user in self.users.items()}

        try:
            with open(self.data_file, "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving user data: {e}")
