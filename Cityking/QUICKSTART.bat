@echo off
REM Quick Start Guide
REM Run this to get step-by-step setup instructions

cls
echo ======================================
echo Custom Minecraft Launcher - Quick Start
echo ======================================
echo.

echo This package contains everything you need to:
echo - Build a custom Minecraft launcher
echo - Create a standalone EXE file
echo - Launch Minecraft with custom settings
echo.

echo OPTION 1: Using Setup Assistant (Recommended)
echo =============================================
echo Run this for an interactive setup wizard:
echo.
echo   python setup_assistant.py
echo.

echo OPTION 2: Quick Build (If you know what you're doing)
echo ======================================================
echo.
echo Step 1: Install dependencies
echo   pip install -r requirements.txt
echo.
echo Step 2: Build the EXE
echo   build.bat
echo.

echo OPTION 3: Manual Build
echo =======================
echo.
echo Step 1: Install dependencies
echo   pip install PyInstaller Pillow
echo.
echo Step 2: Create icon
echo   python create_icon.py
echo.
echo Step 3: Build executable
echo   python build.py
echo.

echo DOCUMENTATION
echo ==============
echo - README.md           - Original project readme
echo - SETUP_GUIDE.md      - Comprehensive setup guide
echo - PROJECT_SUMMARY.md  - Complete project documentation
echo.

echo FILE STRUCTURE
echo ==============
echo CityKing-launcher/
echo ├── Launcher/                 # Main launcher folder
echo │   ├── launcher.py          # Source code
echo │   ├── versions/            # Game versions (you add these)
echo │   ├── assets/              # Game assets
echo │   ├── libraries/           # Game libraries
echo │   ├── runtime/java/        # Optional Java runtime
echo │   └── logs/                # Error logs
echo │
echo ├── build.bat                # Windows build script
echo ├── build.py                 # PyInstaller wrapper
echo ├── create_icon.py           # Icon generator
echo ├── setup_assistant.py       # Interactive setup
echo └── requirements.txt         # Python dependencies
echo.

echo REQUIREMENTS
echo ============
echo - Windows 7 or later
echo - Python 3.10+ (for building only)
echo - Java 8+ (for running Minecraft)
echo.

echo WHAT'S INCLUDED
echo ===============
echo ✓ Complete launcher source code (launcher.py)
echo ✓ Build scripts (PyInstaller configuration)
echo ✓ Setup automation (setup_assistant.py)
echo ✓ Icon generator (create_icon.py)
echo ✓ Documentation (README, SETUP_GUIDE, PROJECT_SUMMARY)
echo ✓ Sample version manifest (1.20.1 template)
echo ✓ Configuration templates (config.json, accounts.json)
echo.

echo NEXT STEPS
echo ==========
echo 1. Choose a setup option above
echo 2. Follow the steps to build launcher.exe
echo 3. Add your Minecraft versions to Launcher/versions/
echo 4. Run launcher.exe
echo.

echo For detailed instructions, open:
echo - SETUP_GUIDE.md (comprehensive)
echo - PROJECT_SUMMARY.md (technical details)
echo.

pause
