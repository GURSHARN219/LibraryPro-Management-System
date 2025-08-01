"""
Script to import PDF books from the pdfs folder into the database.
"""

import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.core.database import DatabaseManager


def get_file_size(file_path):
    """Get file size in bytes"""
    try:
        return os.path.getsize(file_path)
    except OSError:
        return 0


def extract_book_info(filename):
    """Extract book information from filename"""
    # Remove .pdf extension
    name = filename.replace(".pdf", "")

    # Try to extract author and title from common patterns
    if " by " in name:
        parts = name.split(" by ")
        title = parts[0].strip()
        author = parts[1].strip()
        # Remove publisher info like "(z-lib.org)"
        author = author.split("(")[0].strip()
    else:
        title = name
        author = "Unknown"

    # Determine category based on keywords
    name_lower = name.lower()
    if any(
        keyword in name_lower
        for keyword in [
            "python",
            "programming",
            "data",
            "deep learning",
            "pandas",
            "numpy",
            "jupyter",
        ]
    ):
        category = "Programming"
    elif any(keyword in name_lower for keyword in ["analysis", "science"]):
        category = "Science"
    else:
        category = "General"

    return title, author, category


def import_pdfs():
    """Import all PDF files from the pdfs folder"""
    print("🔄 Starting PDF import process...")

    # Initialize database
    db = DatabaseManager("data/library_data.db")

    # PDF directory
    pdf_dir = Path("pdfs")

    if not pdf_dir.exists():
        print("❌ PDFs directory not found!")
        return

    # Get all PDF files
    pdf_files = list(pdf_dir.glob("*.pdf"))

    if not pdf_files:
        print("📚 No PDF files found in the pdfs directory.")
        return

    print(f"📖 Found {len(pdf_files)} PDF files to import...")

    imported_count = 0
    skipped_count = 0

    for pdf_file in pdf_files:
        filename = pdf_file.name
        file_path = str(pdf_file)
        file_size = get_file_size(file_path)

        # Extract book information
        title, author, category = extract_book_info(filename)

        print(f"\n📘 Processing: {filename}")
        print(f"   Title: {title}")
        print(f"   Author: {author}")
        print(f"   Category: {category}")
        print(f"   Size: {file_size:,} bytes")

        # Try to add book to database
        success = db.add_book(
            title=title,
            author=author,
            category=category,
            description=f"PDF Book imported from {filename}",
            file_path=file_path,
            file_size=file_size,
        )

        if success:
            print(f"   ✅ Successfully imported!")
            imported_count += 1
        else:
            print(f"   ⚠️  Skipped (already exists or error)")
            skipped_count += 1

    print(f"\n🎉 Import completed!")
    print(f"   ✅ Imported: {imported_count} books")
    print(f"   ⚠️  Skipped: {skipped_count} books")
    print(f"   📊 Total processed: {len(pdf_files)} files")


if __name__ == "__main__":
    import_pdfs()
