"""
Console-based Library Management System with database integration.
Features email/password authentication and SQLite database storage.
"""

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from core.database import DatabaseManager
import re
from datetime import datetime


class LibraryConsole:
    """Console-based Library Management System with database integration"""

    def __init__(self):
        self.db = DatabaseManager("data/library_data.db")
        self.current_user = None

    def validate_email(self, email: str) -> bool:
        """Validate email format"""
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return re.match(pattern, email) is not None

    def validate_password(self, password: str) -> bool:
        """Validate password (minimum 6 characters)"""
        return len(password) >= 6

    def register_user(self):
        """Register a new user with email and password"""
        print("\n" + "=" * 50)
        print("           USER REGISTRATION")
        print("=" * 50)

        while True:
            username = input("Enter username: ").strip()
            if not username:
                print("❌ Username cannot be empty.")
                continue
            break

        while True:
            email = input("Enter your email: ").strip().lower()
            if not email:
                print("❌ Email cannot be empty.")
                continue
            if not self.validate_email(email):
                print("❌ Invalid email format. Please try again.")
                continue
            break

        while True:
            password = input("Enter password (min 6 characters): ").strip()
            if not password:
                print("❌ Password cannot be empty.")
                continue
            if not self.validate_password(password):
                print("❌ Password must be at least 6 characters long.")
                continue
            break

        confirm_password = input("Confirm password: ").strip()
        if password != confirm_password:
            print("❌ Passwords do not match. Registration failed.")
            return

        print("\nSelect user type:")
        print("1. Student")
        print("2. Faculty")
        print("3. Admin")

        while True:
            try:
                choice = int(input("Enter choice (1-3): "))
                user_types = {1: "Student", 2: "Faculty", 3: "Admin"}
                if choice in user_types:
                    user_type = user_types[choice]
                    break
                else:
                    print("❌ Invalid choice. Please enter 1, 2, or 3.")
            except ValueError:
                print("❌ Please enter a valid number.")

        if self.db.create_user(username, email, password, user_type):
            print(f"✅ User '{username}' registered successfully as {user_type}!")
        else:
            print("❌ Registration failed. Username or email already exists.")

    def login_user(self):
        """Login user with email and password"""
        print("\n" + "=" * 50)
        print("              USER LOGIN")
        print("=" * 50)

        email = input("Enter your email: ").strip().lower()
        password = input("Enter your password: ").strip()

        user = self.db.authenticate_user(email, password)
        if user:
            self.current_user = user
            print(f"✅ Welcome back, {user['username']}! ({user['user_type']})")
            return True
        else:
            print("❌ Invalid email or password. Login failed.")
            return False

    def logout_user(self):
        """Logout current user"""
        if self.current_user:
            print(f"👋 Goodbye, {self.current_user['username']}!")
            self.current_user = None

    def display_available_books(self):
        """Display all available books"""
        books = self.db.get_available_books()

        print("\n" + "=" * 80)
        print("                     AVAILABLE BOOKS")
        print("=" * 80)

        if not books:
            print("📚 No books are currently available.")
        else:
            print(f"{'ID':<4} {'Title':<30} {'Author':<20} {'Category':<15}")
            print("-" * 80)
            for book in books:
                print(
                    f"{book['id']:<4} {book['title'][:29]:<30} {book['author'][:19]:<20} {book['category']:<15}"
                )

        print("=" * 80)

    def search_books(self):
        """Search for books"""
        print("\n" + "=" * 50)
        print("              SEARCH BOOKS")
        print("=" * 50)

        print("Search by:")
        print("1. Title")
        print("2. Author")
        print("3. Category")

        while True:
            try:
                choice = int(input("Enter choice (1-3): "))
                search_types = {1: "title", 2: "author", 3: "category"}
                if choice in search_types:
                    search_by = search_types[choice]
                    break
                else:
                    print("❌ Invalid choice. Please enter 1, 2, or 3.")
            except ValueError:
                print("❌ Please enter a valid number.")

        query = input(f"Enter {search_by} to search: ").strip()
        if not query:
            print("❌ Search query cannot be empty.")
            return

        books = self.db.search_books(query, search_by)

        print(f"\n🔍 Search results for '{query}' in {search_by}:")
        print("-" * 80)

        if not books:
            print("📚 No books found matching your search.")
        else:
            print(
                f"{'ID':<4} {'Title':<25} {'Author':<18} {'Category':<12} {'Status':<10} {'Borrower':<15}"
            )
            print("-" * 80)
            for book in books:
                borrower = book["borrower"] if book["borrower"] else ""
                print(
                    f"{book['id']:<4} {book['title'][:24]:<25} {book['author'][:17]:<18} "
                    f"{book['category'][:11]:<12} {book['status']:<10} {borrower[:14]:<15}"
                )

    def borrow_book(self):
        """Borrow a book"""
        print("\n" + "=" * 50)
        print("              BORROW BOOK")
        print("=" * 50)

        self.display_available_books()

        if not self.db.get_available_books():
            return

        try:
            book_id = int(input("\nEnter the ID of the book to borrow: "))
        except ValueError:
            print("❌ Please enter a valid book ID number.")
            return

        while True:
            try:
                days = input("Enter loan period in days (default 14): ").strip()
                days = int(days) if days else 14
                if days <= 0 or days > 90:
                    print("❌ Loan period must be between 1 and 90 days.")
                    continue
                break
            except ValueError:
                print("❌ Please enter a valid number of days.")

        success, message = self.db.borrow_book(book_id, self.current_user["id"], days)
        if success:
            print(f"✅ {message}")
        else:
            print(f"❌ {message}")

    def return_book(self):
        """Return a borrowed book"""
        print("\n" + "=" * 50)
        print("              RETURN BOOK")
        print("=" * 50)

        borrowed_books = self.db.get_borrowed_books_by_user(self.current_user["id"])

        if not borrowed_books:
            print("📚 You haven't borrowed any books.")
            return

        print("Your borrowed books:")
        print(f"{'ID':<4} {'Title':<30} {'Author':<20} {'Due Date':<12} {'Status':<10}")
        print("-" * 80)

        for book in borrowed_books:
            status = "⚠️ OVERDUE" if book["is_overdue"] else "📅 Due"
            print(
                f"{book['id']:<4} {book['title'][:29]:<30} {book['author'][:19]:<20} "
                f"{book['due_date']:<12} {status:<10}"
            )

        try:
            book_id = int(input("\nEnter the ID of the book to return: "))
        except ValueError:
            print("❌ Please enter a valid book ID number.")
            return

        success, message = self.db.return_book(book_id, self.current_user["id"])
        if success:
            print(f"✅ {message}")
        else:
            print(f"❌ {message}")

    def view_my_books(self):
        """View books borrowed by current user"""
        print("\n" + "=" * 60)
        print(f"         BOOKS BORROWED BY {self.current_user['username'].upper()}")
        print("=" * 60)

        borrowed_books = self.db.get_borrowed_books_by_user(self.current_user["id"])

        if not borrowed_books:
            print("📚 You haven't borrowed any books.")
        else:
            print(
                f"{'ID':<4} {'Title':<25} {'Author':<18} {'Borrowed':<12} {'Due Date':<12} {'Status':<10}"
            )
            print("-" * 85)

            for book in borrowed_books:
                status = "⚠️ OVERDUE" if book["is_overdue"] else "✅ Active"
                print(
                    f"{book['id']:<4} {book['title'][:24]:<25} {book['author'][:17]:<18} "
                    f"{book['borrowed_date']:<12} {book['due_date']:<12} {status:<10}"
                )

        print("=" * 60)

    def add_book(self):
        """Add a new book to the library"""
        print("\n" + "=" * 50)
        print("              ADD NEW BOOK")
        print("=" * 50)

        title = input("Enter book title: ").strip()
        if not title:
            print("❌ Book title cannot be empty.")
            return

        author = input("Enter author (default: Unknown): ").strip()
        author = author if author else "Unknown"

        isbn = input("Enter ISBN (optional): ").strip()

        print("\nSelect category:")
        categories = [
            "General",
            "Fiction",
            "Non-Fiction",
            "Science",
            "History",
            "Biography",
            "Programming",
        ]
        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")

        while True:
            try:
                choice = int(input("Enter category choice (1-7): "))
                if 1 <= choice <= len(categories):
                    category = categories[choice - 1]
                    break
                else:
                    print(
                        f"❌ Invalid choice. Please enter a number between 1 and {len(categories)}."
                    )
            except ValueError:
                print("❌ Please enter a valid number.")

        try:
            year_input = input("Enter publication year (optional): ").strip()
            publication_year = int(year_input) if year_input else None
        except ValueError:
            publication_year = None

        description = input("Enter book description (optional): ").strip()

        if self.db.add_book(
            title, author, isbn, category, publication_year, description
        ):
            print(f"✅ Book '{title}' added successfully!")
        else:
            print("❌ Failed to add book. Title might already exist.")

    def view_library_stats(self):
        """View library statistics (Admin only)"""
        if self.current_user["user_type"] != "Admin":
            print("❌ Access denied. Admin privileges required.")
            return

        stats = self.db.get_library_statistics()

        print("\n" + "=" * 50)
        print("           LIBRARY STATISTICS")
        print("=" * 50)
        print(f"📚 Total Books:      {stats['total_books']}")
        print(f"✅ Available Books:  {stats['available_books']}")
        print(f"📖 Borrowed Books:   {stats['borrowed_books']}")
        print(f"⚠️  Overdue Books:    {stats['overdue_books']}")
        print(f"👥 Total Users:      {stats['total_users']}")
        print(f"📂 Categories:       {stats['categories']}")
        print("=" * 50)

    def view_overdue_books(self):
        """View overdue books (Admin only)"""
        if self.current_user["user_type"] != "Admin":
            print("❌ Access denied. Admin privileges required.")
            return

        overdue_books = self.db.get_overdue_books()

        print("\n" + "=" * 80)
        print("                    OVERDUE BOOKS")
        print("=" * 80)

        if not overdue_books:
            print("✅ No overdue books!")
        else:
            print(
                f"{'ID':<4} {'Title':<25} {'Borrower':<15} {'Due Date':<12} {'Days Overdue':<12}"
            )
            print("-" * 80)

            for book in overdue_books:
                print(
                    f"{book['id']:<4} {book['title'][:24]:<25} {book['borrower'][:14]:<15} "
                    f"{book['due_date']:<12} {book['days_overdue']:<12}"
                )

        print("=" * 80)

    def user_menu(self):
        """Display user menu after login"""
        while True:
            print(f"\n{'='*60}")
            print(
                f"    LIBRARY SYSTEM - Welcome {self.current_user['username']} ({self.current_user['user_type']})"
            )
            print(f"{'='*60}")
            print("1. 📚 Display Available Books")
            print("2. 🔍 Search Books")
            print("3. 📖 Borrow a Book")
            print("4. 📤 Return a Book")
            print("5. 📝 View My Borrowed Books")
            print("6. ➕ Add New Book")

            if self.current_user["user_type"] == "Admin":
                print("7. 📊 View Library Statistics")
                print("8. ⚠️  View Overdue Books")
                print("9. 👋 Logout")
            else:
                print("7. 👋 Logout")

            print("=" * 60)

            try:
                max_choice = 9 if self.current_user["user_type"] == "Admin" else 7
                choice = int(input(f"Enter your choice (1-{max_choice}): "))

                if choice == 1:
                    self.display_available_books()
                elif choice == 2:
                    self.search_books()
                elif choice == 3:
                    self.borrow_book()
                elif choice == 4:
                    self.return_book()
                elif choice == 5:
                    self.view_my_books()
                elif choice == 6:
                    self.add_book()
                elif choice == 7:
                    if self.current_user["user_type"] == "Admin":
                        self.view_library_stats()
                    else:
                        self.logout_user()
                        break
                elif choice == 8 and self.current_user["user_type"] == "Admin":
                    self.view_overdue_books()
                elif choice == 9 and self.current_user["user_type"] == "Admin":
                    self.logout_user()
                    break
                else:
                    print(
                        f"❌ Invalid choice. Please enter a number between 1 and {max_choice}."
                    )

            except ValueError:
                print("❌ Please enter a valid number.")

            input("\n📍 Press Enter to continue...")

    def main_menu(self):
        """Display main menu"""
        while True:
            print("\n" + "=" * 60)
            print("    🏛️  LIBRARY MANAGEMENT SYSTEM - CONSOLE VERSION")
            print("=" * 60)
            print("1. 🔐 Login")
            print("2. 📝 Register New Account")
            print("3. ❌ Exit")
            print("=" * 60)

            try:
                choice = int(input("Enter your choice (1-3): "))

                if choice == 1:
                    if self.login_user():
                        self.user_menu()
                elif choice == 2:
                    self.register_user()
                elif choice == 3:
                    print("\n👋 Thank you for using the Library Management System!")
                    print("📚 Happy reading! Goodbye!")
                    break
                else:
                    print("❌ Invalid choice. Please enter 1, 2, or 3.")

            except ValueError:
                print("❌ Please enter a valid number.")

            input("\n📍 Press Enter to continue...")

    def initialize_sample_data(self):
        """Initialize some sample books if database is empty"""
        stats = self.db.get_library_statistics()
        if stats["total_books"] == 0:
            print("📚 Initializing sample books...")

            sample_books = [
                (
                    "The Hobbit",
                    "J.R.R. Tolkien",
                    "9780547928227",
                    "Fiction",
                    1937,
                    "A classic fantasy adventure about Bilbo Baggins.",
                ),
                (
                    "1984",
                    "George Orwell",
                    "9780451524935",
                    "Fiction",
                    1949,
                    "A dystopian social science fiction novel.",
                ),
                (
                    "To Kill a Mockingbird",
                    "Harper Lee",
                    "9780446310789",
                    "Fiction",
                    1960,
                    "A novel about racial injustice and moral growth.",
                ),
                (
                    "The Great Gatsby",
                    "F. Scott Fitzgerald",
                    "9780743273565",
                    "Fiction",
                    1925,
                    "A classic American novel about the Jazz Age.",
                ),
                (
                    "Pride and Prejudice",
                    "Jane Austen",
                    "9780141439518",
                    "Fiction",
                    1813,
                    "A romantic novel about Elizabeth Bennet and Mr. Darcy.",
                ),
                (
                    "Python Programming",
                    "Various Authors",
                    "9781234567890",
                    "Programming",
                    2020,
                    "Complete guide to Python programming language.",
                ),
                (
                    "Data Structures and Algorithms",
                    "Various Authors",
                    "9781234567891",
                    "Programming",
                    2019,
                    "Comprehensive guide to DSA concepts.",
                ),
                (
                    "World History",
                    "Various Historians",
                    "9781234567892",
                    "History",
                    2018,
                    "A comprehensive overview of world historical events.",
                ),
                (
                    "Introduction to Physics",
                    "Various Authors",
                    "9781234567893",
                    "Science",
                    2021,
                    "Fundamental concepts in physics for beginners.",
                ),
                (
                    "Steve Jobs Biography",
                    "Walter Isaacson",
                    "9781451648539",
                    "Biography",
                    2011,
                    "The official biography of Apple co-founder Steve Jobs.",
                ),
            ]

            for title, author, isbn, category, year, description in sample_books:
                self.db.add_book(title, author, isbn, category, year, description)

            print(f"✅ Added {len(sample_books)} sample books to the library!")


def main():
    """Main function to run the console application"""
    try:
        print("🔄 Initializing Library Management System...")
        library_console = LibraryConsole()

        # Initialize sample data if needed
        library_console.initialize_sample_data()

        print("✅ System initialized successfully!")

        # Start the main menu
        library_console.main_menu()

    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
