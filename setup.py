#!/usr/bin/env python3
"""
Setup script for PDF Library Management System
Helps users install dependencies and prepare the application for first use.
"""

import os
import sys
import subprocess
import platform


def print_header():
    """Print welcome header"""
    print("=" * 60)
    print("📚 PDF Library Management System - Setup")
    print("=" * 60)
    print()


def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    print(f"🐍 Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required!")
        print("Please update your Python installation.")
        return False

    print("✅ Python version is compatible")
    return True


def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")

    try:
        # Upgrade pip first
        print("Upgrading pip...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--upgrade", "pip"]
        )

        # Install requirements
        print("Installing required packages...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )

        print("✅ Dependencies installed successfully!")
        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False
    except FileNotFoundError:
        print("❌ Error: requirements.txt not found!")
        return False


def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")

    directories = ["data", "pdfs", "pics"]

    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        else:
            print(f"Directory already exists: {directory}")

    print("✅ Directories ready!")


def check_system_info():
    """Display system information"""
    print(f"\n💻 System Information:")
    print(f"   OS: {platform.system()} {platform.release()}")
    print(f"   Platform: {platform.platform()}")
    print(f"   Architecture: {platform.architecture()[0]}")


def create_sample_config():
    """Create sample configuration if it doesn't exist"""
    config_file = "config.json"

    if not os.path.exists(config_file):
        print(f"\n⚙️ Creating sample configuration: {config_file}")

        sample_config = """{
    "app": {
        "name": "PDF Library Management System",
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
}"""

        try:
            with open(config_file, "w") as f:
                f.write(sample_config)
            print("✅ Configuration file created!")
        except Exception as e:
            print(f"❌ Error creating config file: {e}")
    else:
        print(f"\n⚙️ Configuration file already exists: {config_file}")


def test_installation():
    """Test if the installation works"""
    print("\n🧪 Testing installation...")

    try:
        # Test importing key modules
        import customtkinter

        print("✅ CustomTkinter import successful")

        import fitz

        print("✅ PyMuPDF import successful")

        from PIL import Image

        print("✅ Pillow import successful")

        print("✅ All dependencies are working correctly!")
        return True

    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False


def print_next_steps():
    """Print instructions for next steps"""
    print("\n🚀 Setup Complete!")
    print("\nNext steps:")
    print("1. Add your PDF files to the 'pdfs/' directory")
    print("2. Run the application: python launcher.py")
    print("3. Choose option 1 for the GUI interface")
    print("4. Create a user account or login")
    print("5. Start managing your PDF library!")
    print("\n📖 For more information, see README.md")
    print("🐛 For issues, check CONTRIBUTING.md")


def main():
    """Main setup function"""
    print_header()

    # Check Python version
    if not check_python_version():
        return False

    # Display system info
    check_system_info()

    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed during dependency installation!")
        return False

    # Create directories
    create_directories()

    # Create sample config
    create_sample_config()

    # Test installation
    if not test_installation():
        print("\n⚠️ Setup completed but there may be issues with dependencies.")
        print("Try running the application to see if it works.")

    # Print next steps
    print_next_steps()

    return True


if __name__ == "__main__":
    try:
        success = main()
        exit_code = 0 if success else 1
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️ Setup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error during setup: {e}")
        sys.exit(1)
