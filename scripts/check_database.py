"""
Quick script to check the PDF library database contents.
"""

import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.core.database import DatabaseManager


def check_database():
    """Check database contents"""
    print("📚 Checking PDF Library Database...")
    print("=" * 50)

    # Initialize database
    db = DatabaseManager("data/library_data.db")

    # Get all books
    books = db.get_all_books()

    print(f"📖 Total Books: {len(books)}")
    print("-" * 50)

    for book in books:
        print(f"📘 {book['title']}")
        print(f"   Author: {book['author']}")
        print(f"   Category: {book['category']}")
        print(f"   File: {book['file_path']}")

        if book["file_size"]:
            size_mb = book["file_size"] / (1024 * 1024)
            print(f"   Size: {size_mb:.1f} MB")

        print(f"   Status: {book['status']}")
        print()


if __name__ == "__main__":
    check_database()
