"""
Built-in PDF Viewer for the Library Management System.
Uses tkinter and PyMuPDF (fitz) for PDF rendering.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import os
import io
from typing import Optional, Callable

try:
    import fitz  # PyMuPDF

    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False

try:
    from PIL import Image, ImageTk

    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


class PDFViewer:
    """Built-in PDF viewer with navigation and zoom functionality"""

    def __init__(
        self, parent, pdf_path: str, close_callback: Optional[Callable] = None
    ):
        self.parent = parent
        self.pdf_path = pdf_path
        self.close_callback = close_callback
        self.doc = None
        self.current_page = 0
        self.total_pages = 0
        self.zoom_level = 1.0
        self.page_images = {}  # Cache for rendered pages
        self.current_image = None

        # Check dependencies
        if not PYMUPDF_AVAILABLE:
            messagebox.showerror(
                "Missing Dependency",
                "PyMuPDF is required for PDF viewing.\nInstall with: pip install PyMuPDF",
            )
            return

        if not PIL_AVAILABLE:
            messagebox.showerror(
                "Missing Dependency",
                "Pillow is required for image display.\nInstall with: pip install Pillow",
            )
            return

        self.create_viewer_window()
        self.load_pdf()

    def create_viewer_window(self):
        """Create the PDF viewer window with improved UI"""
        self.window = ctk.CTkToplevel(self.parent)
        self.window.title(f"PDF Library Viewer - {os.path.basename(self.pdf_path)}")
        self.window.geometry("1200x900")

        # Make window resizable
        self.window.grid_rowconfigure(1, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        # Set window properties for better integration
        self.window.transient(self.parent)
        self.window.grab_set()  # Make modal to parent

        # Center window relative to parent
        self.center_window()

        # Control panel with improved design
        self.create_control_panel()

        # PDF display area
        self.create_display_area()

        # Status bar
        self.create_status_bar()

        # Bind keyboard shortcuts
        self.bind_shortcuts()

        # Focus window for keyboard shortcuts
        self.window.focus_set()

        # Handle window close
        self.window.protocol("WM_DELETE_WINDOW", self.close_viewer)

    def center_window(self):
        """Center the PDF viewer window relative to parent"""
        self.window.update_idletasks()

        # Get parent window position and size
        parent_x = self.parent.winfo_x()
        parent_y = self.parent.winfo_y()
        parent_width = self.parent.winfo_width()
        parent_height = self.parent.winfo_height()

        # Get viewer window size
        viewer_width = self.window.winfo_width()
        viewer_height = self.window.winfo_height()

        # Calculate center position
        center_x = parent_x + (parent_width - viewer_width) // 2
        center_y = parent_y + (parent_height - viewer_height) // 2

        # Ensure window stays on screen
        center_x = max(0, center_x)
        center_y = max(0, center_y)

        self.window.geometry(f"+{center_x}+{center_y}")

    def create_control_panel(self):
        """Create the control panel with navigation and zoom buttons"""
        control_frame = ctk.CTkFrame(self.window, height=70, corner_radius=10)
        control_frame.grid(row=0, column=0, sticky="ew", padx=15, pady=(15, 10))
        control_frame.grid_propagate(False)

        # Left side - Back button and file info
        left_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        left_frame.pack(side="left", fill="y", padx=15)

        # Enhanced Back button with icon
        self.back_btn = ctk.CTkButton(
            left_frame,
            text="← Back to Library",
            command=self.close_viewer,
            width=140,
            height=40,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#dc2626",
            hover_color="#b91c1c",
            corner_radius=8,
        )
        self.back_btn.pack(side="left", pady=15)

        # File info with better styling
        filename = os.path.basename(self.pdf_path)
        if len(filename) > 35:
            filename = filename[:32] + "..."

        file_label = ctk.CTkLabel(
            left_frame,
            text=f"📄 {filename}",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#e5e7eb",
        )
        file_label.pack(side="left", padx=(20, 0), pady=15)

        # Center - Navigation controls with enhanced styling
        nav_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        nav_frame.pack(side="left", expand=True, fill="y", padx=25)

        nav_inner = ctk.CTkFrame(nav_frame, fg_color="#2d3748", corner_radius=8)
        nav_inner.pack(expand=True, pady=10)

        self.prev_btn = ctk.CTkButton(
            nav_inner,
            text="◀ Previous",
            command=self.previous_page,
            width=80,
            height=40,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#4a5568",
            hover_color="#2d3748",
            corner_radius=6,
        )
        self.prev_btn.pack(side="left", padx=8, pady=5)

        # Page info and jump with better layout
        page_frame = ctk.CTkFrame(nav_inner, fg_color="transparent")
        page_frame.pack(side="left", padx=12, pady=5)

        self.page_label = ctk.CTkLabel(
            page_frame,
            text="Page 0 of 0",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#f7fafc",
        )
        self.page_label.pack()

        jump_frame = ctk.CTkFrame(page_frame, fg_color="transparent")
        jump_frame.pack(pady=(8, 0))

        ctk.CTkLabel(
            jump_frame, text="Go to:", font=ctk.CTkFont(size=10), text_color="#a0aec0"
        ).pack(side="left")

        self.page_entry = ctk.CTkEntry(
            jump_frame, width=60, height=28, font=ctk.CTkFont(size=10), corner_radius=4
        )
        self.page_entry.pack(side="left", padx=4)
        self.page_entry.bind("<Return>", self.jump_to_page)

        self.next_btn = ctk.CTkButton(
            nav_inner,
            text="Next ▶",
            command=self.next_page,
            width=80,
            height=40,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#4a5568",
            hover_color="#2d3748",
            corner_radius=6,
        )
        self.next_btn.pack(side="left", padx=8, pady=5)

        # Right side - Enhanced Zoom controls
        zoom_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        zoom_frame.pack(side="right", fill="y", padx=15)

        zoom_container = ctk.CTkFrame(zoom_frame, fg_color="#1a365d", corner_radius=8)
        zoom_container.pack(expand=True, pady=10)

        zoom_inner = ctk.CTkFrame(zoom_container, fg_color="transparent")
        zoom_inner.pack(padx=8, pady=5)

        self.zoom_out_btn = ctk.CTkButton(
            zoom_inner,
            text="🔍−",
            command=self.zoom_out,
            width=45,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#2c5282",
            hover_color="#2a4365",
            corner_radius=6,
        )
        self.zoom_out_btn.pack(side="left", padx=2)

        self.zoom_label = ctk.CTkLabel(
            zoom_inner,
            text="100%",
            font=ctk.CTkFont(size=12, weight="bold"),
            width=60,
            text_color="#f7fafc",
        )
        self.zoom_label.pack(side="left", padx=8)

        self.zoom_in_btn = ctk.CTkButton(
            zoom_inner,
            text="🔍+",
            command=self.zoom_in,
            width=45,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#2c5282",
            hover_color="#2a4365",
            corner_radius=6,
        )
        self.zoom_in_btn.pack(side="left", padx=2)

        reset_zoom_btn = ctk.CTkButton(
            zoom_inner,
            text="Reset",
            command=self.reset_zoom,
            width=60,
            height=40,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#2d3748",
            hover_color="#1a202c",
            corner_radius=6,
        )
        reset_zoom_btn.pack(side="left", padx=6)

    def create_display_area(self):
        """Create the PDF display area with scrollbars"""
        # Main display frame with enhanced styling
        display_frame = ctk.CTkFrame(
            self.window,
            fg_color="#0f172a",
            corner_radius=12,
            border_width=2,
            border_color="#1e293b",
        )
        display_frame.grid(row=1, column=0, sticky="nsew", padx=15, pady=10)
        display_frame.grid_rowconfigure(0, weight=1)
        display_frame.grid_columnconfigure(0, weight=1)

        # Canvas with scrollbars and better styling
        self.canvas = tk.Canvas(
            display_frame, bg="#0f172a", highlightthickness=0, bd=0, relief="flat"
        )

        # Enhanced scrollbars with custom styling
        style = ttk.Style()
        style.theme_use("clam")

        # Configure scrollbar colors
        style.configure(
            "Vertical.TScrollbar",
            background="#1e293b",
            troughcolor="#0f172a",
            bordercolor="#334155",
            arrowcolor="#64748b",
            darkcolor="#1e293b",
            lightcolor="#334155",
        )

        v_scrollbar = ttk.Scrollbar(
            display_frame, orient="vertical", command=self.canvas.yview
        )
        h_scrollbar = ttk.Scrollbar(
            display_frame, orient="horizontal", command=self.canvas.xview
        )

        self.canvas.configure(
            yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set
        )

        # Grid layout with padding
        self.canvas.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        v_scrollbar.grid(row=0, column=1, sticky="ns", pady=5)
        h_scrollbar.grid(row=1, column=0, sticky="ew", padx=5)

        # Bind mouse events for better interaction
        self.canvas.bind("<MouseWheel>", self.on_mousewheel)
        self.canvas.bind("<Button-4>", self.on_mousewheel)  # Linux
        self.canvas.bind("<Button-5>", self.on_mousewheel)  # Linux
        self.canvas.bind(
            "<Button-1>", lambda e: self.canvas.focus_set()
        )  # Focus on click

    def create_status_bar(self):
        """Create enhanced status bar with file info"""
        status_frame = ctk.CTkFrame(
            self.window, height=40, corner_radius=8, fg_color="#1e293b"
        )
        status_frame.grid(row=2, column=0, sticky="ew", padx=15, pady=(10, 15))
        status_frame.grid_propagate(False)

        self.status_bar = ctk.CTkLabel(
            status_frame,
            text="Loading PDF...",
            font=ctk.CTkFont(size=12),
            anchor="w",
            text_color="#e2e8f0",
            height=40,
        )
        self.status_bar.pack(fill="x", padx=15, pady=8)

    def bind_shortcuts(self):
        """Bind keyboard shortcuts"""
        shortcuts = [
            ("<Left>", lambda e: self.previous_page()),
            ("<Right>", lambda e: self.next_page()),
            ("<Prior>", lambda e: self.previous_page()),  # Page Up
            ("<Next>", lambda e: self.next_page()),  # Page Down
            ("<Control-plus>", lambda e: self.zoom_in()),
            (
                "<Control-equal>",
                lambda e: self.zoom_in(),
            ),  # For keyboards without numpad
            ("<Control-minus>", lambda e: self.zoom_out()),
            ("<Control-0>", lambda e: self.reset_zoom()),
            ("<Escape>", lambda e: self.close_viewer()),
        ]

        for key, func in shortcuts:
            self.window.bind(key, func)

    def close_viewer(self):
        """Close the PDF viewer and return to library"""
        try:
            # Release PDF document
            if self.doc:
                self.doc.close()
                self.doc = None

            # Clear image cache
            self.page_images.clear()

            # Remove grab and focus
            try:
                self.window.grab_release()
            except:
                pass

            # Call close callback if provided
            if self.close_callback:
                self.close_callback()

            # Destroy window
            self.window.destroy()

            # Return focus to parent
            if self.parent and hasattr(self.parent, "focus_set"):
                self.parent.focus_set()

        except Exception as e:
            print(f"Error closing PDF viewer: {e}")
            try:
                self.window.destroy()
            except:
                pass

    def load_pdf(self):
        """Load PDF document with better error handling"""
        try:
            if not os.path.exists(self.pdf_path):
                messagebox.showerror("Error", f"PDF file not found: {self.pdf_path}")
                self.close_viewer()
                return

            # Update status
            self.status_bar.configure(text="Loading PDF document...")
            self.window.update()

            self.doc = fitz.open(self.pdf_path)
            self.total_pages = len(self.doc)
            self.current_page = 0

            if self.total_pages == 0:
                messagebox.showerror(
                    "Error", "PDF file appears to be empty or corrupted."
                )
                self.close_viewer()
                return

            self.update_page_info()
            self.display_page()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load PDF: {str(e)}")
            self.close_viewer()

    def display_page(self):
        """Display current page with improved rendering"""
        if not self.doc:
            return

        try:
            # Show loading status
            self.status_bar.configure(
                text=f"Rendering page {self.current_page + 1} of {self.total_pages}..."
            )
            self.window.update_idletasks()

            # Check cache first
            cache_key = f"{self.current_page}_{self.zoom_level:.2f}"
            if cache_key in self.page_images:
                photo = self.page_images[cache_key]
            else:
                # Render page with high quality
                page = self.doc[self.current_page]

                # Calculate zoom matrix
                mat = fitz.Matrix(self.zoom_level, self.zoom_level)
                pix = page.get_pixmap(matrix=mat, alpha=False)

                # Convert to PIL Image
                img_data = pix.tobytes("ppm")
                pil_img = Image.open(io.BytesIO(img_data))

                # Convert to PhotoImage
                photo = ImageTk.PhotoImage(pil_img)

                # Cache management - keep only recent pages
                if len(self.page_images) > 15:
                    # Remove oldest cache entries
                    keys_to_remove = list(self.page_images.keys())[:5]
                    for key in keys_to_remove:
                        del self.page_images[key]

                self.page_images[cache_key] = photo

            # Clear canvas and display image
            self.canvas.delete("all")

            # Center the image
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            img_width = photo.width()
            img_height = photo.height()

            # Calculate position to center image
            x = max(0, (canvas_width - img_width) // 2)
            y = max(0, (canvas_height - img_height) // 2)

            self.canvas.create_image(x, y, anchor="nw", image=photo)

            # Update canvas scroll region
            scroll_width = max(img_width, canvas_width)
            scroll_height = max(img_height, canvas_height)
            self.canvas.configure(scrollregion=(0, 0, scroll_width, scroll_height))

            # Keep a reference to prevent garbage collection
            self.current_image = photo

            # Update status with enhanced information
            file_size = os.path.getsize(self.pdf_path) / (1024 * 1024)
            zoom_percent = int(self.zoom_level * 100)

            status_text = (
                f"📄 Page {self.current_page + 1} of {self.total_pages} • "
                f"📊 {file_size:.1f} MB • "
                f"🔍 {zoom_percent}% • "
                f"⌨️ Use arrow keys or mouse wheel to navigate • "
                f"ESC to close"
            )

            self.status_bar.configure(text=status_text)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to display page: {str(e)}")
            print(f"Display error: {e}")

    def update_page_info(self):
        """Update page information display"""
        self.page_label.configure(
            text=f"Page {self.current_page + 1} of {self.total_pages}"
        )

        # Update button states
        self.prev_btn.configure(state="normal" if self.current_page > 0 else "disabled")
        self.next_btn.configure(
            state="normal" if self.current_page < self.total_pages - 1 else "disabled"
        )

    def previous_page(self):
        """Go to previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self.update_page_info()
            self.display_page()

    def next_page(self):
        """Go to next page"""
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self.update_page_info()
            self.display_page()

    def jump_to_page(self, event=None):
        """Jump to specific page"""
        try:
            page_num = int(self.page_entry.get()) - 1  # Convert to 0-based index
            if 0 <= page_num < self.total_pages:
                self.current_page = page_num
                self.update_page_info()
                self.display_page()
                self.page_entry.delete(0, "end")  # Clear entry
            else:
                messagebox.showerror(
                    "Error", f"Page number must be between 1 and {self.total_pages}"
                )
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid page number")

    def zoom_in(self):
        """Increase zoom level"""
        if self.zoom_level < 3.0:  # Max 300%
            self.zoom_level += 0.25
            self.update_zoom_display()
            self.display_page()

    def zoom_out(self):
        """Decrease zoom level"""
        if self.zoom_level > 0.25:  # Min 25%
            self.zoom_level -= 0.25
            self.update_zoom_display()
            self.display_page()

    def reset_zoom(self):
        """Reset zoom to 100%"""
        self.zoom_level = 1.0
        self.update_zoom_display()
        self.display_page()

    def update_zoom_display(self):
        """Update zoom level display"""
        zoom_percent = int(self.zoom_level * 100)
        self.zoom_label.configure(text=f"{zoom_percent}%")

        # Update button states
        self.zoom_in_btn.configure(
            state="normal" if self.zoom_level < 3.0 else "disabled"
        )
        self.zoom_out_btn.configure(
            state="normal" if self.zoom_level > 0.25 else "disabled"
        )

    def on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        # Scroll vertically
        if event.delta:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        elif event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")


def check_pdf_viewer_dependencies():
    """Check if required dependencies are installed"""
    missing = []

    if not PYMUPDF_AVAILABLE:
        missing.append("PyMuPDF")

    if not PIL_AVAILABLE:
        missing.append("Pillow")

    return missing


def install_pdf_dependencies():
    """Install required dependencies for PDF viewer"""
    import subprocess
    import sys

    dependencies = ["PyMuPDF", "Pillow"]

    print("📦 Installing PDF viewer dependencies...")
    for dep in dependencies:
        try:
            print(f"Installing {dep}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"✅ {dep} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {dep}: {e}")
            return False

    print("🎉 All dependencies installed successfully!")
    return True


if __name__ == "__main__":
    # Test the PDF viewer
    root = ctk.CTk()
    root.withdraw()  # Hide main window

    # Check for test PDF
    test_pdf = "pdfs/Python 2024.pdf"
    if os.path.exists(test_pdf):
        viewer = PDFViewer(root, test_pdf)
        root.mainloop()
    else:
        print("No test PDF found. Place a PDF file at 'pdfs/Python 2024.pdf' to test.")
