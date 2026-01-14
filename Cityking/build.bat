@echo off
REM Build script for Custom Minecraft Launcher
REM This script builds the launcher.exe using PyInstaller

echo ======================================
echo Custom Minecraft Launcher - Build
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python 3.10+ is required but not found
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo Checking dependencies...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install PyInstaller
)

pip show pillow >nul 2>&1
if errorlevel 1 (
    echo Installing Pillow for icon generation...
    pip install Pillow
)

echo.
echo Creating launcher icon...
python create_icon.py

echo.
echo Building launcher executable...
python build.py

if errorlevel 1 (
    echo.
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo ======================================
echo Build complete!
echo ======================================
echo.
echo Your launcher.exe is ready in:
echo Launcher\dist\launcher.exe
echo.
echo To use the launcher:
echo 1. Copy launcher.exe to your Minecraft installation
echo 2. Place your game versions in the 'versions' folder
echo 3. Run launcher.exe
echo.
pause
