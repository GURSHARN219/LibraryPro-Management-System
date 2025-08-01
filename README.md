# 📚 LibraryPro Management System

A modern, professional PDF library management system with built-in PDF viewer, user authentication, and comprehensive book management features. Built with Python and CustomTkinter for a sleek, modern interface.

![Main Application](./pics/Screenshot%202025-08-01%20152628.png)

## 🌟 Key Features

### 📖 **Digital Library Management**
- **PDF Collection Organization**: Manage your entire PDF book collection in one place
- **Smart Categorization**: Organize books by categories, authors, genres, and custom tags
- **Advanced Search**: Quickly find books with powerful search and filtering capabilities
- **Book Metadata**: Track titles, authors, publication dates, descriptions, and more
- **Database-Driven**: Robust SQLite database for reliable data storage

### 🖥️ **Built-in PDF Viewer**
- **Professional Interface**: Modern dark theme with intuitive navigation controls
- **Full-Screen Reading**: Immersive reading experience with distraction-free interface
- **Navigation Controls**: Previous/Next page buttons, jump-to-page functionality
- **Zoom Features**: Smooth zoom in/out with reset to 100% option
- **Keyboard Shortcuts**: Arrow keys navigation, Ctrl+/- for zoom, ESC to close
- **Seamless Integration**: Opens directly within the application without external programs

![PDF Viewer Interface](./pics/Screenshot%202025-08-01%20152701.png)

### 👤 **User Management System**
- **Secure Authentication**: User registration and login with encrypted credentials
- **Personal Libraries**: Individual user accounts with separate book collections
- **Session Management**: Automatic login persistence and secure session handling
- **User Profiles**: Customizable user settings and preferences

### 🎨 **Modern UI/UX Design**
- **Professional Dark Theme**: Eye-friendly interface perfect for extended reading
- **Responsive Layout**: Adapts beautifully to different screen sizes and resolutions  
- **Intuitive Navigation**: Clean, modern interface suitable for users of all skill levels
- **CustomTkinter Framework**: Leverages the latest in Python GUI technology

## 📸 Application Screenshots

### 🚀 Smart Launcher
![Application Launcher](./pics/Screenshot%202025-08-01%20152729.png)

Choose between GUI and console interfaces with our intelligent launcher.

### 📚 Main Library Interface
![Library Management](./pics/Screenshot%202025-08-01%20152738.png)

Browse, search, and manage your PDF collection with an intuitive interface.

### 🔍 Professional PDF Viewer
![PDF Viewer Controls](./pics/Screenshot%202025-08-01%20152757.png)

Full-featured PDF viewer with navigation, zoom, and professional controls.

### 📖 Immersive Reading Experience
![PDF Reading](./pics/Screenshot%202025-08-01%20152814.png)

Clean, distraction-free reading with professional typography and spacing.

### ⚙️ Advanced Features
![Advanced Features](./pics/Screenshot%202025-08-01%20152828.png)

Comprehensive book management and library organization tools.

## 🚀 Quick Start Guide

### System Requirements
- **Python**: 3.8 or higher
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **RAM**: 512MB minimum (1GB recommended)
- **Storage**: 100MB for application + space for your PDF collection
- **Display**: 1024x768 minimum resolution (1920x1080 recommended)

### Installation

#### Option 1: Automated Setup (Recommended)
```bash
# Clone the repository
git clone https://github.com/GURSHARN219/LibraryPro-Management-System.git
cd LibraryPro-Management-System

# Run the automated setup
python setup.py
```

#### Option 2: Manual Installation
```bash
# Clone the repository
git clone https://github.com/GURSHARN219/LibraryPro-Management-System.git
cd LibraryPro-Management-System

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python launcher.py
```

### First Launch
1. **Start the application**: `python launcher.py`
2. **Choose GUI interface**: Select option 1 for the best experience
3. **Create account**: Register a new user account or login with existing credentials
4. **Add your PDFs**: Place PDF files in the `pdfs/` folder or use the import feature
5. **Start reading**: Double-click any book to open it in the built-in viewer

## 🛠️ Technical Architecture

### Dependencies
```
customtkinter>=5.2.0    # Modern GUI framework
PyMuPDF>=1.20.0         # PDF processing and rendering
Pillow>=8.0.0           # Image processing for PDF display
```

### Project Structure
```
📦 LibraryPro-Management-System/
├── 📄 launcher.py              # Main application entry point
├── 📄 setup.py                 # Automated setup script
├── 📄 requirements.txt         # Python dependencies
├── 📄 config.json             # Application configuration
├── 📄 README.md               # This documentation
├── 📄 .gitignore             # Git ignore patterns
│
├── 📁 src/                    # Source code
│   ├── 📁 core/               # Core functionality
│   │   ├── 📄 database.py     # Database management and ORM
│   │   └── 📄 __init__.py
│   │
│   └── 📁 gui/                # User interface components
│       ├── 📄 gui.py          # Main application window
│       ├── 📄 pdf_viewer.py   # Built-in PDF viewer
│       ├── 📄 config.py       # UI configuration and themes
│       └── 📄 __init__.py
│
├── 📁 data/                   # Application data
│   ├── 📄 library_data.db     # Main library database
│   └── 📄 user_data.db        # User authentication database
│
├── 📁 pdfs/                   # PDF file storage
│   └── 📄 [Your PDF files]
│
├── 📁 pics/                   # Screenshots and documentation
│   └── 📄 [Application screenshots]
│
└── 📁 docs/                   # Additional documentation
    └── 📄 [Technical documentation]
```

## 🎯 Usage Guide

### Managing Your Library

#### Adding Books
1. **Direct File Addition**: Copy PDF files to the `pdfs/` directory
2. **Import Feature**: Use the built-in import function to add books with metadata
3. **Batch Import**: Add multiple books simultaneously with automatic metadata detection

#### Organizing Your Collection
- **Categories**: Create custom categories for different genres or topics
- **Search & Filter**: Find books instantly by title, author, category, or content
- **Sorting Options**: Sort by title, author, date added, or file size
- **Bookmarks**: Save your reading progress and favorite sections

#### Reading Experience
- **One-Click Access**: Double-click any book to open in the built-in viewer
- **Navigation**: Use Previous/Next buttons or arrow keys for page navigation
- **Zoom Control**: Zoom in/out for comfortable reading at any size
- **Full-Screen Mode**: Distraction-free reading experience
- **Quick Exit**: Press ESC or click "Back to Library" to return

### Advanced Features

#### User Management
- **Multiple Users**: Support for multiple user accounts on the same system
- **Personal Libraries**: Each user maintains their own separate book collection
- **Reading Preferences**: Customizable settings for zoom, theme, and layout

#### Search & Discovery
- **Full-Text Search**: Search within PDF content (coming soon)
- **Advanced Filters**: Filter by multiple criteria simultaneously
- **Recent Books**: Quick access to recently opened books
- **Favorites**: Mark and quickly access your favorite books

## 🔧 Configuration

### Application Settings
Edit `config.json` to customize:
```json
{
    "app": {
        "name": "LibraryPro Management System",
        "version": "1.0.0",
        "theme": "dark"
    },
    "database": {
        "path": "data/library_data.db"
    },
    "pdf_storage": {
        "path": "pdfs/"
    },
    "ui": {
        "window_size": "1200x800",
        "theme": "dark"
    }
}
```

### Customization Options
- **Theme Settings**: Modify colors and appearance in `src/gui/config.py`
- **Window Sizes**: Adjust default window dimensions
- **PDF Storage**: Change the default PDF storage location
- **Database Location**: Specify custom database file locations

## 🐛 Troubleshooting

### Common Issues

#### Application Won't Start
```bash
# Check Python version
python --version  # Should be 3.8 or higher

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check for error messages
python launcher.py
```

#### PDF Viewer Issues
- **PDFs won't open**: Ensure PyMuPDF is installed (`pip install PyMuPDF`)
- **Slow performance**: Try reducing zoom level or clearing the image cache
- **Display issues**: Update graphics drivers and ensure adequate RAM

#### Database Problems
- **Corrupted database**: Delete files in `data/` folder to reset
- **Permission errors**: Ensure write permissions for the `data/` directory
- **Connection issues**: Check that no other instances are running

### Performance Optimization
- **Large Libraries**: The system handles thousands of books efficiently
- **Memory Usage**: PDF viewer uses intelligent caching to minimize RAM usage
- **Storage**: Database uses efficient compression for metadata storage

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup
```bash
# Fork and clone the repository
git clone https://github.com/YOUR-USERNAME/LibraryPro-Management-System.git
cd LibraryPro-Management-System

# Create development environment
python -m venv dev-env
source dev-env/bin/activate  # On Windows: dev-env\Scripts\activate

# Install development dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/  # When test suite is available
```

### Areas for Contribution
- **PDF Processing**: Enhanced metadata extraction and full-text search
- **UI/UX**: Additional themes and customization options
- **Features**: Import/export functionality, cloud synchronization
- **Testing**: Comprehensive test suite development
- **Documentation**: Tutorials, API documentation, and user guides

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Third-Party Licenses
- **CustomTkinter**: MIT License
- **PyMuPDF**: GNU AGPL
- **Pillow**: PIL Software License

## 🙏 Acknowledgments

- **CustomTkinter Team**: For the excellent modern GUI framework
- **PyMuPDF Developers**: For powerful PDF processing capabilities
- **Python Community**: For the amazing ecosystem and libraries
- **Open Source Contributors**: For inspiration and code examples

## 📞 Support & Community

### Getting Help
- **Issues**: Report bugs and request features on [GitHub Issues](https://github.com/GURSHARN219/LibraryPro-Management-System/issues)
- **Discussions**: Join community discussions on [GitHub Discussions](https://github.com/GURSHARN219/LibraryPro-Management-System/discussions)
- **Documentation**: Check the `docs/` folder for detailed technical documentation

### Stay Updated
- **Releases**: Watch the repository for new version notifications
- **Changelog**: See [CHANGELOG.md](CHANGELOG.md) for version history
- **Roadmap**: Check GitHub Projects for upcoming features

---

## ⭐ Show Your Support

If you find this project helpful, please consider:
- ⭐ **Starring** the repository
- 🐛 **Reporting** any issues you encounter
- 💡 **Suggesting** new features or improvements
- 🤝 **Contributing** code or documentation
- 📢 **Sharing** with others who might find it useful

**Made with ❤️ for book lovers, students, researchers, and PDF enthusiasts worldwide**

---

*Last updated: August 1, 2025 | Version 1.0.0*
