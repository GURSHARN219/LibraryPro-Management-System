"""
Smart Launcher for LibraryPro Management System
Allows users to choose between GUI and Console versions with automatic dependency management.
"""

import subprocess
import sys
import os
import importlib.util


def check_package(package_name):
    """Check if a package is installed"""
    try:
        spec = importlib.util.find_spec(package_name)
        return spec is not None
    except ImportError:
        return False


def install_package(package_name):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return True
    except subprocess.CalledProcessError:
        return False


def check_and_install_dependencies():
    """Check and install required dependencies"""
    required_packages = ["customtkinter"]
    missing_packages = []
    
    for package in required_packages:
        if not check_package(package):
            missing_packages.append(package)
    
    if missing_packages:
        print("🔍 Checking dependencies...")
        print(f"📦 Missing packages: {', '.join(missing_packages)}")
        
        response = input("📥 Do you want to install missing packages? (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            print("📦 Installing dependencies...")
            for package in missing_packages:
                print(f"   Installing {package}...")
                if install_package(package):
                    print(f"   ✅ {package} installed successfully!")
                else:
                    print(f"   ❌ Failed to install {package}")
                    return False
            print("✅ All dependencies installed successfully!")
            return True
        else:
            print("⚠️  Cannot run GUI version without dependencies.")
            return False
    return True


def run_gui():
    """Run the GUI version"""
    try:
        # Check dependencies first
        if not check_and_install_dependencies():
            print("❌ Failed to install required dependencies for GUI version.")
            return False
        
        print("🚀 Starting LibraryPro GUI...")
        
        # Import and run GUI
        gui_path = os.path.join("src", "gui", "gui.py")
        if os.path.exists(gui_path):
            subprocess.run([sys.executable, gui_path])
        else:
            print("❌ GUI file not found!")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error running GUI: {str(e)}")
        return False


def run_console():
    """Run the console version"""
    try:
        print("🚀 Starting LibraryPro Console...")
        
        # Import and run console
        console_path = os.path.join("src", "console", "console.py")
        if os.path.exists(console_path):
            subprocess.run([sys.executable, console_path])
        else:
            print("❌ Console file not found!")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error running console: {str(e)}")
        return False


def show_banner():
    """Display application banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════════════════════╗
    ║                                                                           ║
    ║     ██╗     ██╗██████╗ ██████╗  █████╗ ██████╗ ██╗   ██╗██████╗ ██████╗   ║
    ║     ██║     ██║██╔══██╗██╔══██╗██╔══██╗██╔══██╗╚██╗ ██╔╝██╔══██╗██╔══██╗  ║
    ║     ██║     ██║██████╔╝██████╔╝███████║██████╔╝ ╚████╔╝ ██████╔╝██████╔╝  ║
    ║     ██║     ██║██╔══██╗██╔══██╗██╔══██║██╔══██╗  ╚██╔╝  ██╔═══╝ ██╔══██╗  ║
    ║     ███████╗██║██████╔╝██║  ██║██║  ██║██║  ██║   ██║   ██║     ██║  ██║  ║
    ║     ╚══════╝╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝     ╚═╝  ╚═╝  ║
    ║                                                                           ║
    ║                  Professional Library Management System                   ║
    ║                            Smart Launcher                                 ║
    ╚═══════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """Main launcher function"""
    show_banner()
    
    print("🎯 Welcome to LibraryPro Management System!")
    print("📖 Choose your preferred interface:")
    print()
    
    while True:
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║                       INTERFACE OPTIONS                     ║")
        print("╠══════════════════════════════════════════════════════════════╣")
        print("║  1. 🖥️  GUI Version    - Modern graphical interface         ║")
        print("║                         (Recommended for new users)         ║")
        print("║                                                              ║")
        print("║  2. 🖤 Console Version - Terminal-based interface           ║")
        print("║                         (For advanced users)                ║")
        print("║                                                              ║")
        print("║  3. ❌ Exit           - Close the launcher                   ║")
        print("╚══════════════════════════════════════════════════════════════╝")
        
        try:
            choice = input("\n🎯 Enter your choice (1-3): ").strip()
            
            if choice == "1":
                print("🖥️  Starting GUI version...")
                if run_gui():
                    break
                else:
                    print("\n⚠️  GUI version failed to start. You can try the console version.")
                    input("📍 Press Enter to continue...")
                    
            elif choice == "2":
                print("🖤 Starting Console version...")
                if run_console():
                    break
                else:
                    print("\n❌ Console version failed to start.")
                    input("📍 Press Enter to continue...")
                    
            elif choice == "3":
                print("\n👋 Thank you for using LibraryPro!")
                print("📚 Happy reading! Goodbye!")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                input("📍 Press Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Launcher interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {str(e)}")
            input("📍 Press Enter to continue...")


if __name__ == "__main__":
    main()
