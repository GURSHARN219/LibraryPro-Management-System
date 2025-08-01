# Contributing to PDF Library Management System

Thank you for your interest in contributing to the PDF Library Management System! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues
- Use the GitHub issue tracker to report bugs
- Include detailed steps to reproduce the issue
- Provide screenshots for UI-related issues
- Include system information (OS, Python version, etc.)

### Suggesting Features
- Check existing issues to avoid duplicates
- Provide clear description of the proposed feature
- Explain the use case and benefits
- Consider implementation complexity

### Code Contributions
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit with clear messages
6. Push to your fork
7. Create a Pull Request

## 🛠️ Development Setup

### Prerequisites
- Python 3.8 or higher
- Git
- Code editor (VS Code recommended)

### Setup Steps
1. **Clone your fork**
   ```bash
   git clone https://github.com/your-username/pdf-library-system.git
   cd pdf-library-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python launcher.py
   ```

## 📝 Code Style Guidelines

### Python Code Style
- Follow PEP 8 conventions
- Use descriptive variable names
- Add docstrings to functions and classes
- Keep functions focused and small
- Use type hints where appropriate

### Example Code Style
```python
def process_pdf_file(file_path: str, user_id: int) -> bool:
    """
    Process a PDF file and add it to the user's library.
    
    Args:
        file_path: Path to the PDF file
        user_id: ID of the user adding the file
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Implementation here
        return True
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return False
```

### GUI Code Guidelines
- Use CustomTkinter widgets consistently
- Follow the established color scheme
- Maintain responsive design principles
- Add proper error handling for user interactions

## 🧪 Testing

### Testing Guidelines
- Test all new features thoroughly
- Test on different operating systems if possible
- Verify PDF viewer functionality with various PDF files
- Test database operations for data integrity

### Manual Testing Checklist
- [ ] Application launches successfully
- [ ] User registration/login works
- [ ] PDF files can be added to library
- [ ] PDF viewer opens and displays files correctly
- [ ] Navigation controls work properly
- [ ] Search functionality works
- [ ] Database operations complete successfully

## 📁 Project Structure

```
src/
├── core/              # Core business logic
│   ├── database.py    # Database operations
│   └── __init__.py
│
└── gui/               # User interface
    ├── gui.py         # Main application window
    ├── pdf_viewer.py  # Built-in PDF viewer
    ├── config.py      # UI configuration
    └── __init__.py
```

### Adding New Features

#### Core Features
- Add database schema changes to `src/core/database.py`
- Implement business logic in appropriate core modules
- Update database version and migration scripts if needed

#### GUI Features
- Add new GUI components to `src/gui/`
- Follow established design patterns
- Maintain consistency with existing UI elements
- Update configuration files as needed

## 🎨 UI/UX Guidelines

### Design Principles
- **Consistency**: Use established patterns and components
- **Accessibility**: Ensure good contrast and readable fonts
- **Responsiveness**: Design works on different screen sizes
- **Intuitive**: User actions should be predictable and clear

### Color Scheme
- Follow the dark theme established in `src/gui/config.py`
- Use consistent colors throughout the application
- Maintain good contrast for readability

## 📋 Pull Request Guidelines

### Before Submitting
- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Commit messages are clear and descriptive
- [ ] No unnecessary files are included

### Pull Request Description
Include:
- Clear description of changes
- Motivation for the changes
- Screenshots for UI changes
- Testing information
- Any breaking changes

### Review Process
- Maintainers will review your PR
- Address any feedback promptly
- Keep PR focused on a single feature/fix
- Be responsive to comments and suggestions

## 🐛 Bug Reports

### Good Bug Report Includes
- **Clear title**: Descriptive summary of the issue
- **Environment**: OS, Python version, application version
- **Steps to reproduce**: Detailed steps to trigger the bug
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Screenshots**: For visual issues
- **Error messages**: Full error text if applicable

## 💡 Feature Requests

### Good Feature Request Includes
- **Clear description**: What the feature should do
- **Use case**: Why this feature is needed
- **Examples**: How it would be used
- **Implementation ideas**: If you have suggestions

## 📖 Documentation

### Documentation Standards
- Keep README.md updated with new features
- Add inline comments for complex code
- Update CHANGELOG.md for significant changes
- Include docstrings for all public functions

### Screenshots
- Place screenshots in `pics/` directory
- Use descriptive filenames
- Keep file sizes reasonable
- Update README.md with new screenshots

## 🙋 Getting Help

### Where to Ask Questions
- GitHub Discussions for general questions
- GitHub Issues for bug reports
- Code comments for implementation questions

### Community Guidelines
- Be respectful and constructive
- Help others when possible
- Follow the code of conduct
- Keep discussions on-topic

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to the PDF Library Management System! 🎉
