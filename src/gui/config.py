"""
GUI constants and configuration for the Library Management System.
Minimal and clean design focused on PDF books.
"""

import customtkinter as ctk

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: system (default), light, dark
ctk.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

# Minimal color scheme - cleaner and simpler
COLORS = {
    "primary": "#2563eb",  # Modern blue
    "secondary": "#0f172a",  # Dark slate
    "accent": "#10b981",  # Green accent
    "danger": "#ef4444",  # Red
    "success": "#22c55e",  # Green
    "warning": "#f59e0b",  # Amber
    "info": "#06b6d4",  # Cyan
    "light": "#f8fafc",  # Light gray
    "dark": "#0f172a",  # Dark background
    "sidebar": "#1e293b",  # Sidebar dark
    "card": "#1e293b",  # Card background
    "text_primary": "#f1f5f9",  # Light text
    "text_secondary": "#94a3b8",  # Muted text
    "border": "#334155",  # Border color
}

# Minimal UI Configuration - smaller, cleaner components
UI_CONFIG = {
    "window_size": "1000x700",  # Smaller window
    "min_window_size": (800, 500),
    "sidebar_width": 200,  # Narrower sidebar
    "content_padding": 15,  # Reduced padding
    "card_padding": 12,  # Smaller cards
    "button_height": 32,  # Smaller buttons
    "input_height": 36,  # Compact inputs
    "font_size_small": 11,
    "font_size_normal": 12,
    "font_size_large": 14,
    "font_size_title": 18,  # Smaller titles
}

# Book categories optimized for PDFs
BOOK_CATEGORIES = {
    "Programming": "#2563eb",
    "Science": "#10b981",
    "General": "#6b7280",
    "Technical": "#8b5cf6",
    "Reference": "#f59e0b",
    "Tutorial": "#06b6d4",
}

# Default configuration
DEFAULT_CONFIG = {
    "theme": "dark",
    "loan_period_days": 14,
    "max_books_per_user": 5,
    "auto_save": True,
    "backup_enabled": True,
}
