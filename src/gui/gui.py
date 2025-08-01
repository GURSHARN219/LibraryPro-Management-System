"""
Modern GUI Library Management System with database integration.
Features email/password authentication and professional design.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta
import threading
import re

from core.database import DatabaseManager

# Import config - handle both direct execution and module import
try:
    from gui.config import COLORS, UI_CONFIG, BOOK_CATEGORIES
except ImportError:
    from config import COLORS, UI_CONFIG, BOOK_CATEGORIES


class LibraryGUI:
    """Main GUI application class with professional design and database integration"""

    def __init__(self):
        # Initialize database with PDF-focused database
        self.db = DatabaseManager("data/library_data.db")
        self.current_user = None

        # Initialize GUI
        self.root = ctk.CTk()
        self.setup_window()
        self.create_login_window()

    def setup_window(self):
        """Setup main window properties - minimal design"""
        self.root.title("PDF Library Manager")
        self.root.geometry(UI_CONFIG["window_size"])
        self.root.minsize(*UI_CONFIG["min_window_size"])

        # Center window on screen
        self.root.update_idletasks()
        width, height = map(int, UI_CONFIG["window_size"].split("x"))
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def validate_email(self, email: str) -> bool:
        """Validate email format"""
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return re.match(pattern, email) is not None

    def format_file_size(self, size_bytes: int) -> str:
        """Format file size in human readable format"""
        if size_bytes == 0:
            return "N/A"
        for unit in ["B", "KB", "MB", "GB"]:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"

    def open_pdf(self, file_path: str):
        """Open PDF file with built-in PDF viewer"""
        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("Error", "PDF file not found!")
            return

        try:
            # Import PDF viewer
            try:
                from gui.pdf_viewer import PDFViewer, check_pdf_viewer_dependencies
            except ImportError:
                from pdf_viewer import PDFViewer, check_pdf_viewer_dependencies

            # Check dependencies
            missing_deps = check_pdf_viewer_dependencies()
            if missing_deps:
                messagebox.showerror(
                    "Missing Dependencies",
                    f"Required packages not installed: {', '.join(missing_deps)}\n"
                    f"Install with: pip install {' '.join(missing_deps)}",
                )
                return

            # Open PDF in built-in viewer
            PDFViewer(self.root, file_path)

        except ImportError:
            # Fallback to system viewer
            self.open_pdf_external(file_path)
        except Exception as e:
            messagebox.showerror("Error", f"Could not open PDF: {str(e)}")
            # Fallback to system viewer
            self.open_pdf_external(file_path)

    def open_pdf_external(self, file_path: str):
        """Fallback: Open PDF file with external system application"""
        try:
            if os.name == "nt":  # Windows
                os.startfile(file_path)
            elif os.name == "posix":  # macOS and Linux
                os.system(
                    f'open "{file_path}"'
                    if sys.platform == "darwin"
                    else f'xdg-open "{file_path}"'
                )
        except Exception as e:
            messagebox.showerror("Error", f"Could not open PDF: {str(e)}")

    def select_pdf_file(self):
        """Open file dialog to select PDF file"""
        from tkinter import filedialog

        file_path = filedialog.askopenfilename(
            title="Select PDF File",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        if file_path:
            self.pdf_file_path.delete(0, "end")
            self.pdf_file_path.insert(0, file_path)

    def create_login_window(self):
        """Create minimal login/register interface"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        # Main container - clean background
        main_frame = ctk.CTkFrame(self.root, fg_color=COLORS["dark"])
        main_frame.pack(fill="both", expand=True)

        # Center container for login form
        center_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        center_frame.pack(expand=True, fill="both")

        # Minimal header - just the title
        title_label = ctk.CTkLabel(
            center_frame,
            text="📚 PDF Library",
            font=ctk.CTkFont(size=UI_CONFIG["font_size_title"], weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(60, 40))

        # Compact login/register tabview
        self.auth_tabview = ctk.CTkTabview(center_frame, width=400, height=350)
        self.auth_tabview.pack(pady=20)

        # Login tab
        login_tab = self.auth_tabview.add("Login")
        self.create_minimal_login_tab(login_tab)

        # Register tab
        register_tab = self.auth_tabview.add("Sign Up")
        self.create_minimal_register_tab(register_tab)

    def create_minimal_login_tab(self, parent):
        """Create minimal login form"""
        # Login form container
        login_frame = ctk.CTkFrame(parent, fg_color="transparent")
        login_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Email field
        self.login_email = ctk.CTkEntry(
            login_frame,
            placeholder_text="Email",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.login_email.pack(pady=(20, 10))

        # Password field
        self.login_password = ctk.CTkEntry(
            login_frame,
            placeholder_text="Password",
            show="*",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.login_password.pack(pady=10)

        # Login button
        login_btn = ctk.CTkButton(
            login_frame,
            text="Login",
            command=self.handle_login,
            width=280,
            height=UI_CONFIG["button_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"], weight="bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["accent"],
        )
        login_btn.pack(pady=20)

        # Bind Enter key
        self.login_password.bind("<Return>", lambda e: self.handle_login())

    def create_minimal_register_tab(self, parent):
        """Create minimal registration form"""
        # Register form container
        register_frame = ctk.CTkFrame(parent, fg_color="transparent")
        register_frame.pack(expand=True, fill="both", padx=20, pady=15)

        # Username field
        self.register_username = ctk.CTkEntry(
            register_frame,
            placeholder_text="Username",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.register_username.pack(pady=(10, 8))

        # Email field
        self.register_email = ctk.CTkEntry(
            register_frame,
            placeholder_text="Email",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.register_email.pack(pady=8)

        # Password field
        self.register_password = ctk.CTkEntry(
            register_frame,
            placeholder_text="Password",
            show="*",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.register_password.pack(pady=8)

        # Confirm password field
        self.register_confirm_password = ctk.CTkEntry(
            register_frame,
            placeholder_text="Confirm Password",
            show="*",
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.register_confirm_password.pack(pady=8)

        # User type selection
        self.register_user_type = ctk.CTkOptionMenu(
            register_frame,
            values=["Student", "Faculty", "Admin"],
            width=280,
            height=UI_CONFIG["input_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"]),
        )
        self.register_user_type.pack(pady=8)

        # Register button
        register_btn = ctk.CTkButton(
            register_frame,
            text="Sign Up",
            command=self.handle_register,
            width=280,
            height=UI_CONFIG["button_height"],
            font=ctk.CTkFont(size=UI_CONFIG["font_size_normal"], weight="bold"),
            fg_color=COLORS["success"],
            hover_color=COLORS["accent"],
        )
        register_btn.pack(pady=15)

    def handle_login(self):
        """Handle user login"""
        email = self.login_email.get().strip().lower()
        password = self.login_password.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if not self.validate_email(email):
            messagebox.showerror("Error", "Please enter a valid email address.")
            return

        # Authenticate user
        user = self.db.authenticate_user(email, password)
        if user:
            self.current_user = user
            messagebox.showinfo("Success", f"Welcome back, {user['username']}!")
            self.create_main_window()
        else:
            messagebox.showerror("Error", "Invalid email or password.")

    def handle_register(self):
        """Handle user registration"""
        username = self.register_username.get().strip()
        email = self.register_email.get().strip().lower()
        password = self.register_password.get().strip()
        confirm_password = self.register_confirm_password.get().strip()
        user_type = self.register_user_type.get()

        # Validate inputs
        if not all([username, email, password, confirm_password]):
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if not self.validate_email(email):
            messagebox.showerror("Error", "Please enter a valid email address.")
            return

        if len(password) < 6:
            messagebox.showerror(
                "Error", "Password must be at least 6 characters long."
            )
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        # Create user
        if self.db.create_user(username, email, password, user_type):
            messagebox.showinfo(
                "Success", f"Account created successfully for {username}!"
            )
            # Switch to login tab
            self.auth_tabview.set("Login")
            self.login_email.delete(0, "end")
            self.login_email.insert(0, email)
        else:
            messagebox.showerror(
                "Error", "Registration failed. Username or email already exists."
            )

    def create_main_window(self):
        """Create main application window after successful login"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()

        # Main container
        self.main_container = ctk.CTkFrame(self.root, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True)

        # Create sidebar
        self.create_sidebar()

        # Create main content area
        self.content_frame = ctk.CTkFrame(self.main_container, fg_color=COLORS["card"])
        self.content_frame.pack(
            side="right", fill="both", expand=True, padx=(0, 10), pady=10
        )

        # Show dashboard by default
        self.show_dashboard()

    def create_sidebar(self):
        """Create navigation sidebar"""
        sidebar = ctk.CTkFrame(
            self.main_container,
            width=UI_CONFIG["sidebar_width"],
            fg_color=COLORS["sidebar"],
        )
        sidebar.pack(side="left", fill="y", padx=(10, 5), pady=10)
        sidebar.pack_propagate(False)

        # User info
        user_frame = ctk.CTkFrame(sidebar, fg_color=COLORS["primary"])
        user_frame.pack(fill="x", padx=10, pady=(10, 20))

        user_label = ctk.CTkLabel(
            user_frame,
            text=f"👤 {self.current_user['username']}\n{self.current_user['user_type']}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        user_label.pack(pady=15)

        # Navigation buttons
        nav_buttons = [
            ("🏠 Dashboard", self.show_dashboard),
            ("📚 Browse Books", self.show_browse_books),
            ("🔍 Search Books", self.show_search_books),
            ("➕ Add Book", self.show_add_book),
            ("📖 My Books", self.show_my_books),
        ]

        # Add admin-only buttons
        if self.current_user["user_type"] == "Admin":
            nav_buttons.extend(
                [
                    ("📊 Statistics", self.show_statistics),
                    ("⚠️ Overdue Books", self.show_overdue_books),
                    ("👥 Manage Users", self.show_manage_users),
                ]
            )

        nav_buttons.append(("🚪 Logout", self.logout))

        for text, command in nav_buttons:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=command,
                width=200,
                height=40,
                font=ctk.CTkFont(size=14),
                fg_color="transparent",
                hover_color=COLORS["primary"],
                anchor="w",
            )
            btn.pack(fill="x", padx=10, pady=2)

    def clear_content(self):
        """Clear main content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        """Show main dashboard"""
        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="📊 Library Dashboard",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 30))

        # Get statistics
        stats = self.db.get_library_statistics()

        # Stats grid
        stats_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        stats_frame.pack(fill="x", padx=20, pady=10)

        # Configure grid
        stats_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Stat cards
        stat_cards = [
            ("📚 Total Books", stats["total_books"], COLORS["info"]),
            ("✅ Available", stats["available_books"], COLORS["success"]),
            ("📖 Borrowed", stats["borrowed_books"], COLORS["warning"]),
            ("⚠️ Overdue", stats["overdue_books"], COLORS["danger"]),
            ("👥 Users", stats["total_users"], COLORS["secondary"]),
            ("📂 Categories", stats["categories"], COLORS["accent"]),
        ]

        for i, (title, value, color) in enumerate(stat_cards):
            row, col = divmod(i, 3)

            card = ctk.CTkFrame(stats_frame, fg_color=color)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="ew")

            ctk.CTkLabel(
                card, text=title, font=ctk.CTkFont(size=14, weight="bold")
            ).pack(pady=(15, 5))
            ctk.CTkLabel(
                card, text=str(value), font=ctk.CTkFont(size=24, weight="bold")
            ).pack(pady=(0, 15))

        # Welcome message
        welcome_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["dark"])
        welcome_frame.pack(fill="x", padx=20, pady=20)

        current_time = datetime.now()
        if current_time.hour < 12:
            greeting = "Good Morning"
        elif current_time.hour < 17:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"

        welcome_text = f"{greeting}, {self.current_user['username']}!\nWelcome to LibraryPro Management System"

        ctk.CTkLabel(
            welcome_frame,
            text=welcome_text,
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=COLORS["text_primary"],
        ).pack(pady=20)

    def show_browse_books(self):
        """Show all books"""
        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="📚 Browse All Books",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Books list
        books_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        books_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        books = self.db.get_all_books()

        if not books:
            ctk.CTkLabel(
                books_frame,
                text="📚 No books in the library yet.",
                font=ctk.CTkFont(size=16),
            ).pack(pady=50)
            return

        # Table headers
        header_frame = ctk.CTkFrame(books_frame, fg_color=COLORS["primary"])
        header_frame.pack(fill="x", pady=(0, 10))

        headers = ["Title", "Author", "Category", "Size", "Status", "Actions"]
        header_frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

        for i, header in enumerate(headers):
            ctk.CTkLabel(
                header_frame, text=header, font=ctk.CTkFont(size=14, weight="bold")
            ).grid(row=0, column=i, padx=5, pady=10, sticky="ew")

        # Book rows
        for book in books:
            book_frame = ctk.CTkFrame(books_frame, fg_color=COLORS["card"])
            book_frame.pack(fill="x", pady=2)
            book_frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

            # Book details
            ctk.CTkLabel(
                book_frame, text=book["title"][:30], font=ctk.CTkFont(size=12)
            ).grid(row=0, column=0, padx=5, pady=8, sticky="w")
            ctk.CTkLabel(
                book_frame, text=book["author"][:20], font=ctk.CTkFont(size=12)
            ).grid(row=0, column=1, padx=5, pady=8, sticky="w")
            ctk.CTkLabel(
                book_frame, text=book["category"], font=ctk.CTkFont(size=12)
            ).grid(row=0, column=2, padx=5, pady=8, sticky="w")

            # File size
            file_size = self.format_file_size(book.get("file_size", 0))
            ctk.CTkLabel(book_frame, text=file_size, font=ctk.CTkFont(size=12)).grid(
                row=0, column=3, padx=5, pady=8, sticky="w"
            )

            # Status with color coding
            status_color = (
                COLORS["success"]
                if book["status"] == "Available"
                else COLORS["warning"]
            )
            status_label = ctk.CTkLabel(
                book_frame,
                text=book["status"],
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=status_color,
            )
            status_label.grid(row=0, column=4, padx=5, pady=8, sticky="w")

            # Action buttons
            action_frame = ctk.CTkFrame(book_frame, fg_color="transparent")
            action_frame.grid(row=0, column=5, padx=5, pady=5, sticky="ew")

            # Open PDF button (always available)
            if book.get("file_path"):
                open_btn = ctk.CTkButton(
                    action_frame,
                    text="📄 Open",
                    command=lambda b=book: self.open_pdf(b["file_path"]),
                    width=60,
                    height=25,
                    font=ctk.CTkFont(size=10),
                    fg_color=COLORS["info"],
                )
                open_btn.pack(side="left", padx=1)

            if book["status"] == "Available":
                borrow_btn = ctk.CTkButton(
                    action_frame,
                    text="📖 Borrow",
                    command=lambda b=book: self.borrow_book_action(b["id"]),
                    width=60,
                    height=25,
                    font=ctk.CTkFont(size=10),
                    fg_color=COLORS["success"],
                )
                borrow_btn.pack(side="left", padx=1)
            else:
                if book["borrower"] == self.current_user["username"]:
                    return_btn = ctk.CTkButton(
                        action_frame,
                        text="📤 Return",
                        command=lambda b=book: self.return_book_action(b["id"]),
                        width=60,
                        height=25,
                        font=ctk.CTkFont(size=10),
                        fg_color=COLORS["accent"],
                    )
                    return_btn.pack(side="left", padx=1)

    def borrow_book_action(self, book_id):
        """Handle book borrowing"""
        # Simple dialog for loan period
        dialog = ctk.CTkInputDialog(
            text="Enter loan period (days):", title="Borrow Book"
        )
        days_str = dialog.get_input()

        if days_str:
            try:
                days = int(days_str) if days_str else 14
                if days <= 0 or days > 90:
                    messagebox.showerror(
                        "Error", "Loan period must be between 1 and 90 days."
                    )
                    return

                success, message = self.db.borrow_book(
                    book_id, self.current_user["id"], days
                )
                if success:
                    messagebox.showinfo("Success", message)
                    self.show_browse_books()  # Refresh the view
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number of days.")

    def return_book_action(self, book_id):
        """Handle book returning"""
        success, message = self.db.return_book(book_id, self.current_user["id"])
        if success:
            messagebox.showinfo("Success", message)
            self.show_browse_books()  # Refresh the view
        else:
            messagebox.showerror("Error", message)

    def show_search_books(self):
        """Show book search interface"""
        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="🔍 Search Books",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Search form
        search_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["dark"])
        search_frame.pack(fill="x", padx=20, pady=10)

        # Search by selection
        ctk.CTkLabel(
            search_frame, text="Search by:", font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        self.search_by = ctk.CTkOptionMenu(
            search_frame,
            values=["title", "author", "category"],
            width=200,
            font=ctk.CTkFont(size=14),
        )
        self.search_by.pack(anchor="w", padx=20, pady=5)

        # Search query
        ctk.CTkLabel(
            search_frame, text="Search query:", font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Enter your search term...",
            width=400,
            height=35,
            font=ctk.CTkFont(size=14),
        )
        self.search_entry.pack(anchor="w", padx=20, pady=5)

        # Search button
        search_btn = ctk.CTkButton(
            search_frame,
            text="🔍 Search",
            command=self.perform_search,
            width=150,
            height=35,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=COLORS["primary"],
        )
        search_btn.pack(anchor="w", padx=20, pady=(10, 20))

        # Bind Enter key
        self.search_entry.bind("<Return>", lambda e: self.perform_search())

        # Results area
        self.search_results_frame = ctk.CTkScrollableFrame(
            self.content_frame, fg_color="transparent"
        )
        self.search_results_frame.pack(fill="both", expand=True, padx=20, pady=10)

    def perform_search(self):
        """Perform book search"""
        query = self.search_entry.get().strip()
        search_by = self.search_by.get()

        if not query:
            messagebox.showerror("Error", "Please enter a search term.")
            return

        # Clear previous results
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()

        # Perform search
        books = self.db.search_books(query, search_by)

        if not books:
            ctk.CTkLabel(
                self.search_results_frame,
                text="📚 No books found matching your search.",
                font=ctk.CTkFont(size=16),
            ).pack(pady=30)
            return

        # Results header
        ctk.CTkLabel(
            self.search_results_frame,
            text=f"🔍 Search Results ({len(books)} found)",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=COLORS["text_primary"],
        ).pack(pady=(0, 20))

        # Display results (similar to browse books)
        for book in books:
            book_card = ctk.CTkFrame(self.search_results_frame, fg_color=COLORS["card"])
            book_card.pack(fill="x", pady=5)

            # Book info
            info_frame = ctk.CTkFrame(book_card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)

            title_label = ctk.CTkLabel(
                info_frame,
                text=book["title"],
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=COLORS["text_primary"],
            )
            title_label.pack(anchor="w")

            details_text = f"Author: {book['author']} | Category: {book['category']} | Status: {book['status']}"
            if book.get("file_size"):
                size_str = self.format_file_size(book["file_size"])
                details_text += f" | Size: {size_str}"
            if book["borrower"]:
                details_text += f" | Borrowed by: {book['borrower']}"

            details_label = ctk.CTkLabel(
                info_frame,
                text=details_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_secondary"],
            )
            details_label.pack(anchor="w", pady=(5, 0))

            # Action buttons frame
            action_frame = ctk.CTkFrame(book_card, fg_color="transparent")
            action_frame.pack(side="right", padx=15, pady=10)

            # Open PDF button
            if book.get("file_path"):
                open_btn = ctk.CTkButton(
                    action_frame,
                    text="📄 Open",
                    command=lambda b=book: self.open_pdf(b["file_path"]),
                    width=70,
                    height=30,
                    font=ctk.CTkFont(size=11),
                    fg_color=COLORS["info"],
                )
                open_btn.pack(side="left", padx=(0, 5))

            # Borrow button
            if book["status"] == "Available":
                borrow_btn = ctk.CTkButton(
                    action_frame,
                    text="📖 Borrow",
                    command=lambda b=book: self.borrow_book_action(b["id"]),
                    width=80,
                    height=30,
                    font=ctk.CTkFont(size=11),
                    fg_color=COLORS["success"],
                )
                borrow_btn.pack(side="left")

    def show_add_book(self):
        """Show add book form"""
        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="➕ Add New Book",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Form frame
        form_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["dark"])
        form_frame.pack(fill="both", expand=True, padx=50, pady=20)

        # Scrollable form
        scroll_form = ctk.CTkScrollableFrame(form_frame, fg_color="transparent")
        scroll_form.pack(fill="both", expand=True, padx=20, pady=20)

        # Form fields
        fields = [
            ("📖 Book Title *", "title"),
            ("✍️ Author", "author"),
            ("🔢 ISBN", "isbn"),
            ("📅 Publication Year", "year"),
            ("📝 Description", "description"),
        ]

        self.add_book_entries = {}

        for label_text, field_name in fields:
            ctk.CTkLabel(
                scroll_form, text=label_text, font=ctk.CTkFont(size=14, weight="bold")
            ).pack(anchor="w", padx=20, pady=(15, 5))

            if field_name == "description":
                entry = ctk.CTkTextbox(
                    scroll_form, width=400, height=80, font=ctk.CTkFont(size=12)
                )
            else:
                entry = ctk.CTkEntry(
                    scroll_form, width=400, height=35, font=ctk.CTkFont(size=12)
                )

            entry.pack(anchor="w", padx=20, pady=5)
            self.add_book_entries[field_name] = entry

        # Category selection
        ctk.CTkLabel(
            scroll_form, text="📂 Category", font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.add_book_category = ctk.CTkOptionMenu(
            scroll_form,
            values=list(BOOK_CATEGORIES.keys()),
            width=400,
            height=35,
            font=ctk.CTkFont(size=12),
        )
        self.add_book_category.pack(anchor="w", padx=20, pady=5)

        # PDF File selection
        ctk.CTkLabel(
            scroll_form,
            text="📄 PDF File (Optional)",
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(anchor="w", padx=20, pady=(15, 5))

        pdf_frame = ctk.CTkFrame(scroll_form, fg_color="transparent")
        pdf_frame.pack(anchor="w", padx=20, pady=5)

        self.pdf_file_path = ctk.CTkEntry(
            pdf_frame,
            width=300,
            height=35,
            font=ctk.CTkFont(size=12),
            placeholder_text="Select PDF file...",
        )
        self.pdf_file_path.pack(side="left", padx=(0, 10))

        select_pdf_btn = ctk.CTkButton(
            pdf_frame,
            text="📁 Browse",
            command=self.select_pdf_file,
            width=80,
            height=35,
            font=ctk.CTkFont(size=12),
            fg_color=COLORS["info"],
        )
        select_pdf_btn.pack(side="left")

        # Add button
        add_btn = ctk.CTkButton(
            scroll_form,
            text="➕ Add Book",
            command=self.handle_add_book,
            width=200,
            height=40,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=COLORS["success"],
        )
        add_btn.pack(pady=30)

    def handle_add_book(self):
        """Handle adding a new book"""
        title = self.add_book_entries["title"].get().strip()
        author = self.add_book_entries["author"].get().strip() or "Unknown"
        isbn = self.add_book_entries["isbn"].get().strip()
        year_str = self.add_book_entries["year"].get().strip()
        description = self.add_book_entries["description"].get("1.0", "end-1c").strip()
        category = self.add_book_category.get()
        pdf_path = self.pdf_file_path.get().strip()

        if not title:
            messagebox.showerror("Error", "Book title is required.")
            return

        # Validate year
        publication_year = None
        if year_str:
            try:
                publication_year = int(year_str)
                if (
                    publication_year < 1000
                    or publication_year > datetime.now().year + 1
                ):
                    messagebox.showerror(
                        "Error", "Please enter a valid publication year."
                    )
                    return
            except ValueError:
                messagebox.showerror("Error", "Publication year must be a number.")
                return

        # Get file size if PDF file is selected
        file_size = 0
        if pdf_path and os.path.exists(pdf_path):
            try:
                file_size = os.path.getsize(pdf_path)
            except OSError:
                file_size = 0

        # Add book to database
        if self.db.add_book(
            title,
            author,
            isbn,
            category,
            publication_year,
            description,
            pdf_path,
            file_size,
        ):
            messagebox.showinfo("Success", f"Book '{title}' added successfully!")
            # Clear form
            for entry in self.add_book_entries.values():
                if hasattr(entry, "delete"):
                    entry.delete(0, "end")
                else:  # textbox
                    entry.delete("1.0", "end")
            self.add_book_category.set("Programming")
            self.pdf_file_path.delete(0, "end")
        else:
            messagebox.showerror(
                "Error", "Failed to add book. Title might already exist."
            )

    def show_my_books(self):
        """Show books borrowed by current user"""
        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="📖 My Borrowed Books",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Get borrowed books
        borrowed_books = self.db.get_borrowed_books_by_user(self.current_user["id"])

        if not borrowed_books:
            ctk.CTkLabel(
                self.content_frame,
                text="📚 You haven't borrowed any books yet.",
                font=ctk.CTkFont(size=16),
            ).pack(pady=50)
            return

        # Books list
        books_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        books_frame.pack(fill="both", expand=True, padx=20, pady=10)

        for book in borrowed_books:
            book_card = ctk.CTkFrame(books_frame, fg_color=COLORS["card"])
            book_card.pack(fill="x", pady=5)

            # Book info
            info_frame = ctk.CTkFrame(book_card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=15)

            title_label = ctk.CTkLabel(
                info_frame,
                text=book["title"],
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=COLORS["text_primary"],
            )
            title_label.pack(anchor="w")

            details_text = f"Author: {book['author']}"
            details_label = ctk.CTkLabel(
                info_frame,
                text=details_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_secondary"],
            )
            details_label.pack(anchor="w", pady=(2, 0))

            dates_text = f"Borrowed: {book['borrowed_date']} | Due: {book['due_date']}"
            dates_label = ctk.CTkLabel(
                info_frame,
                text=dates_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_secondary"],
            )
            dates_label.pack(anchor="w", pady=(2, 0))

            # Status and return button
            button_frame = ctk.CTkFrame(book_card, fg_color="transparent")
            button_frame.pack(side="right", padx=15, pady=15)

            if book["is_overdue"]:
                status_label = ctk.CTkLabel(
                    button_frame,
                    text="⚠️ OVERDUE",
                    font=ctk.CTkFont(size=12, weight="bold"),
                    text_color=COLORS["danger"],
                )
                status_label.pack(pady=(0, 5))

            return_btn = ctk.CTkButton(
                button_frame,
                text="📤 Return",
                command=lambda b=book: self.return_book_action(b["id"]),
                width=100,
                height=30,
                font=ctk.CTkFont(size=12),
                fg_color=COLORS["info"],
            )
            return_btn.pack()

    def show_statistics(self):
        """Show library statistics (Admin only)"""
        if self.current_user["user_type"] != "Admin":
            self.show_access_denied()
            return

        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="📊 Library Statistics",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 30))

        # Get statistics
        stats = self.db.get_library_statistics()

        # Statistics display
        stats_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["dark"])
        stats_frame.pack(fill="both", expand=True, padx=30, pady=20)

        # Configure grid
        stats_frame.grid_columnconfigure((0, 1), weight=1)

        stat_items = [
            ("📚 Total Books", stats["total_books"]),
            ("✅ Available Books", stats["available_books"]),
            ("📖 Borrowed Books", stats["borrowed_books"]),
            ("⚠️ Overdue Books", stats["overdue_books"]),
            ("👥 Total Users", stats["total_users"]),
            ("📂 Categories", stats["categories"]),
        ]

        for i, (label, value) in enumerate(stat_items):
            row, col = divmod(i, 2)

            stat_frame = ctk.CTkFrame(stats_frame, fg_color=COLORS["card"])
            stat_frame.grid(row=row, column=col, padx=20, pady=15, sticky="ew")

            ctk.CTkLabel(
                stat_frame,
                text=label,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=COLORS["text_primary"],
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                stat_frame,
                text=str(value),
                font=ctk.CTkFont(size=32, weight="bold"),
                text_color=COLORS["accent"],
            ).pack(pady=(0, 20))

    def show_overdue_books(self):
        """Show overdue books (Admin only)"""
        if self.current_user["user_type"] != "Admin":
            self.show_access_denied()
            return

        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="⚠️ Overdue Books",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Get overdue books
        overdue_books = self.db.get_overdue_books()

        if not overdue_books:
            ctk.CTkLabel(
                self.content_frame,
                text="✅ No overdue books!",
                font=ctk.CTkFont(size=18, weight="bold"),
                text_color=COLORS["success"],
            ).pack(pady=50)
            return

        # Overdue books list
        books_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        books_frame.pack(fill="both", expand=True, padx=20, pady=10)

        for book in overdue_books:
            book_card = ctk.CTkFrame(books_frame, fg_color=COLORS["danger"])
            book_card.pack(fill="x", pady=5)

            # Book info
            info_frame = ctk.CTkFrame(book_card, fg_color="transparent")
            info_frame.pack(fill="both", expand=True, padx=15, pady=15)

            title_label = ctk.CTkLabel(
                info_frame,
                text=f"⚠️ {book['title']}",
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=COLORS["text_primary"],
            )
            title_label.pack(anchor="w")

            details_text = f"Author: {book['author']} | Borrower: {book['borrower']} ({book['email']})"
            details_label = ctk.CTkLabel(
                info_frame,
                text=details_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_primary"],
            )
            details_label.pack(anchor="w", pady=(2, 0))

            overdue_text = (
                f"Due Date: {book['due_date']} | Days Overdue: {book['days_overdue']}"
            )
            overdue_label = ctk.CTkLabel(
                info_frame,
                text=overdue_text,
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=COLORS["text_primary"],
            )
            overdue_label.pack(anchor="w", pady=(2, 0))

    def show_manage_users(self):
        """Show user management (Admin only)"""
        if self.current_user["user_type"] != "Admin":
            self.show_access_denied()
            return

        self.clear_content()

        # Title
        title_label = ctk.CTkLabel(
            self.content_frame,
            text="👥 Manage Users",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text_primary"],
        )
        title_label.pack(pady=(20, 20))

        # Get all users
        users = self.db.get_all_users()

        # Users list
        users_frame = ctk.CTkScrollableFrame(self.content_frame, fg_color="transparent")
        users_frame.pack(fill="both", expand=True, padx=20, pady=10)

        for user in users:
            user_card = ctk.CTkFrame(users_frame, fg_color=COLORS["card"])
            user_card.pack(fill="x", pady=5)

            # User info
            info_frame = ctk.CTkFrame(user_card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=15)

            name_label = ctk.CTkLabel(
                info_frame,
                text=f"👤 {user['username']}",
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=COLORS["text_primary"],
            )
            name_label.pack(anchor="w")

            details_text = f"Email: {user['email']} | Type: {user['user_type']}"
            details_label = ctk.CTkLabel(
                info_frame,
                text=details_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_secondary"],
            )
            details_label.pack(anchor="w", pady=(2, 0))

            reg_date = datetime.fromisoformat(user["registration_date"]).strftime(
                "%Y-%m-%d"
            )
            date_text = f"Registered: {reg_date}"
            date_label = ctk.CTkLabel(
                info_frame,
                text=date_text,
                font=ctk.CTkFont(size=12),
                text_color=COLORS["text_secondary"],
            )
            date_label.pack(anchor="w", pady=(2, 0))

    def show_access_denied(self):
        """Show access denied message"""
        self.clear_content()

        ctk.CTkLabel(
            self.content_frame,
            text="🚫 Access Denied",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["danger"],
        ).pack(pady=(100, 20))

        ctk.CTkLabel(
            self.content_frame,
            text="You don't have permission to access this feature.",
            font=ctk.CTkFont(size=16),
            text_color=COLORS["text_secondary"],
        ).pack(pady=10)

    def logout(self):
        """Logout user and return to login screen"""
        self.current_user = None
        self.create_login_window()

    def run(self):
        """Start the GUI application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def on_closing(self):
        """Handle window closing"""
        self.root.destroy()


def main():
    """Main function to run the GUI application"""
    try:
        app = LibraryGUI()
        app.run()
    except ImportError:
        print("Error: CustomTkinter is not installed!")
        print("Please install it using: pip install customtkinter")
        input("Press Enter to exit...")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
