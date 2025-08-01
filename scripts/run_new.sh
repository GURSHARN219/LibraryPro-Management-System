#!/bin/bash
# LibraryPro Unix/Linux Launcher Script

echo "========================================"
echo "   LibraryPro Management System"
echo "========================================"
echo ""

# Navigate to project root
cd "$(dirname "$0")/.."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "ERROR: Python is not installed"
        echo "Please install Python 3.7+ from your package manager"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo "Starting LibraryPro..."
$PYTHON_CMD launcher.py

echo ""
echo "LibraryPro closed."
read -p "Press Enter to continue..."
