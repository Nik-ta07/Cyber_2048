@echo off
echo Building Cyber 2048 Educational Tools
echo =====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

echo Installing required packages...
pip install pygame requests pyinstaller

echo.
echo Building Cyber2048.exe...
pyinstaller --onefile --console --name=Cyber2048 cyber_2048.py

if errorlevel 1 (
    echo ERROR: Failed to build Cyber2048.exe
    pause
    exit /b 1
)

echo.
echo Building Remove.exe...
pyinstaller --onefile --console --name=Remove Remove.py

if errorlevel 1 (
    echo ERROR: Failed to build Remove.exe
    pause
    exit /b 1
)

echo.
echo Moving executables to current directory...
move dist\Cyber2048.exe . >nul 2>&1
move dist\Remove.exe . >nul 2>&1

echo.
echo Cleaning up build files...
rmdir /s /q build >nul 2>&1
rmdir /s /q dist >nul 2>&1
del *.spec >nul 2>&1

echo.
echo =====================================
echo Build completed successfully!
echo.
echo Generated files:
echo   - Cyber2048.exe (The game with persistence)
echo   - Remove.exe (Removal tool)
echo.
echo Usage:
echo   1. Run Cyber2048.exe on target system
echo   2. Use Remove.exe to clean up when done
echo.
echo WARNING: For authorized educational use only!
echo =====================================
pause
