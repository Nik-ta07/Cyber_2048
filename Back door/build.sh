#!/bin/bash
echo "Building Cyber 2048 Educational Tools"
echo "====================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7+ and try again"
    exit 1
fi

echo "Installing required packages..."
pip3 install pygame requests pyinstaller psutil

echo
echo "Building Cyber2048.exe..."
pyinstaller --onefile --console --name=Cyber2048 cyber_2048.py

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build Cyber2048.exe"
    exit 1
fi

echo
echo "Building Remove.exe..."
pyinstaller --onefile --console --name=Remove Remove.py

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build Remove.exe"
    exit 1
fi

echo
echo "Moving executables to current directory..."
mv dist/Cyber2048.exe . 2>/dev/null
mv dist/Remove.exe . 2>/dev/null

echo
echo "Cleaning up build files..."
rm -rf build dist *.spec 2>/dev/null

echo
echo "====================================="
echo "Build completed successfully!"
echo
echo "Generated files:"
echo "  - Cyber2048.exe (The game with persistence)"
echo "  - Remove.exe (Removal tool)"
echo
echo "Usage:"
echo "  1. Run Cyber2048.exe on target system"
echo "  2. Use Remove.exe to clean up when done"
echo
echo "WARNING: For authorized educational use only!"
echo "====================================="
