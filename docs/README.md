# 📚 LibraryPro - Professional Library Management System

A comprehensive, modern Library Management System with both professional GUI and classic console interfaces, built with Python and CustomTkinter.

## ✨ Professional Features

### 🎨 Modern Professional UI (library_gui.py)
- **Premium Design**: Professional dark theme with custom color palette
- **Responsive Layout**: Card-based responsive grid system that adapts to screen sizes
- **Enhanced Navigation**: Icon-based sidebar with hover effects and color-coded sections
- **Interactive Dashboard**: Statistics cards with time-based greetings and quick actions
- **Modern Forms**: Icon-enhanced input fields with real-time validation
- **Advanced Search**: Intelligent search with suggestions, tips, and category filtering
- **Professional Dialogs**: Custom-styled dialog boxes with enhanced user experience
- **Visual Feedback**: Color-coded status indicators and smooth transitions

### 🏗️ Enhanced Architecture
- **Advanced Book Management**: 
  - Complete book metadata (title, author, ISBN, category, description, publication year)
  - Color-coded category system with visual badges
  - Book cover placeholders with category-based coloring
  - Advanced search and filtering capabilities
  - Detailed book information views with borrow history

- **Smart User System**:
  - Multiple user types (Student, Faculty, Admin) with different permissions
  - User profiles with avatar indicators
  - Registration with comprehensive form validation
  - Role-based access control

- **Professional Loan Management**:
  - Configurable loan periods with due date calculation
  - Overdue book tracking with visual alerts
  - Complete borrow history for each book
  - Return workflow with confirmation dialogs

### 💻 Console Version (main.py)
- **Classic Interface**: Clean, lightweight console-based interface
- **Essential Features**: Core book operations with simple navigation
- **Quick Access**: Fast text-based interaction for power users

## 🚀 Quick Start

### Option 1: Use the Launcher (Recommended)
```bash
python launcher.py
```
The launcher will let you choose between GUI and console versions and automatically install dependencies.

### Option 2: Run Directly

#### GUI Version:
```bash
pip install customtkinter
python library_gui.py
```

#### Console Version:
```bash
python main.py
```

## 📋 Requirements

- Python 3.7+
- CustomTkinter (for GUI version)
- tkinter (usually included with Python)

Install dependencies:
```bash
pip install -r requirements.txt
```

## 🏗️ Project Structure

```
📦 Library Management System
├── 📄 launcher.py          # Application launcher
├── 📄 library_gui.py       # Modern GUI version
├── 📄 main.py             # Console version
├── 📄 requirements.txt    # Dependencies
├── 📄 README.md          # This file
├── 📄 library_data.json  # Book data (auto-generated)
└── 📄 users_data.json    # User data (auto-generated)
```

## 🎯 How to Use

### GUI Version

1. **First Time Setup**:
   - Run the application
   - Register a new user account
   - Login with your credentials

2. **Adding Books**:
   - Click "➕ Add Book" in the sidebar
   - Fill in book details (title is required)
   - Click "Add Book"

3. **Browsing Books**:
   - Click "📖 Browse Books" to see all books
   - Use category filter to narrow down results
   - Click "ℹ️ Info" for detailed book information

4. **Searching Books**:
   - Click "🔍 Search Books"
   - Enter search term and select search type
   - View results with detailed information

5. **Borrowing Books**:
   - Find a book (browse or search)
   - Click "📖 Borrow" on available books
   - Set loan period (default 14 days)
   - Confirm borrowing

6. **Managing Borrowed Books**:
   - Click "📝 My Books" to see borrowed books
   - View due dates and overdue status
   - Click "📤 Return" to return books

7. **Admin Features** (Admin users only):
   - Click "👥 Manage Users" to manage user accounts
   - View "📊 Reports" for analytics and overdue books

### Console Version

1. **Main Menu**:
   - Choose to login or register
   - Exit the application

2. **User Menu** (after login):
   - Display available books
   - Borrow a book
   - Return a book
   - View your borrowed books
   - Add a new book
   - Logout

## 🔧 Advanced Features

### Data Persistence
- All data is automatically saved to JSON files
- Books: `library_data.json`
- Users: `users_data.json`
- Data is loaded automatically on startup

### Book Categories
- Fiction, Non-Fiction, Science, History, Biography, Programming, General
- Custom categories can be added
- Filter books by category

### User Types
- **Student**: Can borrow and return books
- **Faculty**: Same as student (future: extended loan periods)
- **Admin**: Can manage users and access reports

### Loan Management
- Configurable loan periods (default 14 days)
- Automatic due date calculation
- Overdue book tracking
- Borrow history for each book

### Search Functionality
- Search by title, author, category, or ISBN
- Case-insensitive search
- Partial matching supported

## 🎨 GUI Features

### Modern Design
- Dark theme with blue accents
- Responsive layout
- Smooth scrolling
- Card-based design for books
- Professional typography

### Navigation
- Sidebar navigation
- Quick action buttons
- Breadcrumb-style information
- Modal dialogs for forms

### Data Visualization
- Dashboard with statistics
- Color-coded status indicators
- Progress tracking
- Analytics reports

## 🔮 Future Enhancements

- **Book Reviews & Ratings**: User reviews and 5-star ratings
- **Recommendation System**: AI-powered book recommendations
- **Email Notifications**: Overdue and reminder emails
- **Barcode Scanning**: ISBN barcode scanner
- **Multi-Library Support**: Support for multiple library branches
- **Mobile App**: React Native mobile application
- **API Integration**: Google Books API for book information
- **Advanced Analytics**: Charts and graphs for usage statistics

## 🐛 Troubleshooting

### Common Issues

1. **CustomTkinter Import Error**:
   ```bash
   pip install customtkinter
   ```

2. **GUI Not Displaying Properly**:
   - Update to latest Python version
   - Ensure tkinter is properly installed
   - Try running in different terminal/environment

3. **Data File Errors**:
   - Delete `.json` files to reset data
   - Check file permissions
   - Ensure write access to application directory

4. **Performance Issues**:
   - Large number of books may slow down browsing
   - Consider implementing pagination for large datasets

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions, please create an issue in the project repository.

---

**Happy Reading! 📚✨**
