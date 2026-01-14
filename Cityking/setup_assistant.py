#!/usr/bin/env python3
"""
Setup Assistant for Custom Minecraft Launcher
Helps with initial setup and configuration
"""

import os
import json
import sys
from pathlib import Path
import subprocess


def print_header():
    """Print welcome header"""
    print("=" * 70)
    print(" " * 15 + "Custom Minecraft Launcher - Setup Assistant")
    print("=" * 70)
    print()


def check_python_version():
    """Check if Python version is 3.10+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print(f"❌ Python 3.10+ required (you have {version.major}.{version.minor})")
        print("   Download from: https://www.python.org/downloads/")
        return False
    print(f"✓ Python {version.major}.{version.minor} detected")
    return True


def check_java():
    """Check if Java is installed"""
    try:
        result = subprocess.run(['where', 'javaw.exe'], capture_output=True, text=True)
        if result.returncode == 0:
            java_path = result.stdout.strip().split('\n')[0]
            print(f"✓ Java found: {java_path}")
            return True
    except:
        pass
    
    try:
        result = subprocess.run(['where', 'java.exe'], capture_output=True, text=True)
        if result.returncode == 0:
            java_path = result.stdout.strip().split('\n')[0]
            print(f"✓ Java found: {java_path}")
            return True
    except:
        pass
    
    print("⚠ Java not found in system PATH")
    print("  You can either:")
    print("  1. Install Java: https://adoptium.net/")
    print("  2. Place Java at: Launcher/runtime/java/bin/javaw.exe")
    return False


def check_dependencies():
    """Check if required packages are installed"""
    print("\nChecking Python packages...")
    
    required = {
        'pyinstaller': 'PyInstaller',
        'PIL': 'Pillow'
    }
    
    missing = []
    for module, name in required.items():
        try:
            __import__(module)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"❌ {name} not found")
            missing.append(name.lower())
    
    if missing:
        print(f"\nInstall missing packages with:")
        print(f"  pip install {' '.join(missing)}")
        return False
    
    return True


def setup_directories():
    """Create necessary directories"""
    print("\nSetting up directories...")
    
    launcher_dir = Path("Launcher")
    dirs = [
        launcher_dir / "assets",
        launcher_dir / "libraries",
        launcher_dir / "versions",
        launcher_dir / "mods",
        launcher_dir / "logs",
        launcher_dir / "runtime" / "java" / "bin"
    ]
    
    for dir_path in dirs:
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"✓ {dir_path}")
    
    return True


def check_config_files():
    """Check if config files exist"""
    print("\nChecking configuration files...")
    
    launcher_dir = Path("Launcher")
    config_file = launcher_dir / "config.json"
    accounts_file = launcher_dir / "accounts.json"
    
    all_exist = True
    
    if config_file.exists():
        print(f"✓ {config_file}")
    else:
        print(f"❌ {config_file} - will be created on first launch")
        all_exist = False
    
    if accounts_file.exists():
        print(f"✓ {accounts_file}")
    else:
        print(f"❌ {accounts_file} - will be created on first launch")
        all_exist = False
    
    return all_exist


def check_launcher_script():
    """Check if launcher.py exists"""
    print("\nChecking launcher script...")
    
    launcher_py = Path("Launcher/launcher.py")
    
    if launcher_py.exists():
        size = launcher_py.stat().st_size
        print(f"✓ {launcher_py} ({size:,} bytes)")
        return True
    else:
        print(f"❌ {launcher_py} not found!")
        return False


def menu():
    """Display main menu"""
    print("\n" + "=" * 70)
    print("Setup Menu")
    print("=" * 70)
    print("1. Check system requirements")
    print("2. Install dependencies")
    print("3. Create default configuration")
    print("4. Generate launcher icon")
    print("5. Run launcher in development mode")
    print("6. Build executable")
    print("0. Exit")
    print()
    return input("Select option (0-6): ").strip()


def install_dependencies():
    """Install missing dependencies"""
    print("\nInstalling dependencies...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
        print("✓ Dependencies installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False


def create_config():
    """Create default configuration"""
    print("\nCreating default configuration...")
    
    launcher_dir = Path("Launcher")
    config_file = launcher_dir / "config.json"
    accounts_file = launcher_dir / "accounts.json"
    
    # Default config
    default_config = {
        "username": "Player",
        "minRam": 512,
        "maxRam": 2048,
        "version": "",
        "javaPath": "auto",
        "checkUpdates": True,
        "theme": "dark"
    }
    
    # Default accounts
    default_accounts = [
        {
            "username": "Player1",
            "lastPlayed": None,
            "favorite": False
        }
    ]
    
    try:
        with open(config_file, 'w') as f:
            json.dump(default_config, f, indent=4)
        print(f"✓ Created {config_file}")
        
        with open(accounts_file, 'w') as f:
            json.dump(default_accounts, f, indent=4)
        print(f"✓ Created {accounts_file}")
        
        return True
    except Exception as e:
        print(f"❌ Error creating config: {e}")
        return False


def generate_icon():
    """Generate launcher icon"""
    print("\nGenerating launcher icon...")
    try:
        subprocess.run([sys.executable, 'create_icon.py'], check=True)
        print("✓ Icon generated successfully")
        return True
    except subprocess.CalledProcessError:
        print("⚠ Icon generation failed (optional, can continue)")
        return False


def run_launcher():
    """Run launcher in development mode"""
    print("\nStarting launcher in development mode...")
    print("Close the launcher window to return to menu\n")
    try:
        subprocess.run([sys.executable, 'Launcher/launcher.py'], check=False)
        return True
    except Exception as e:
        print(f"❌ Error running launcher: {e}")
        return False


def build_executable():
    """Build launcher executable"""
    print("\nBuilding launcher executable...")
    print("This may take a minute or two...\n")
    try:
        subprocess.run([sys.executable, 'build.py'], check=True)
        print("\n✓ Build completed successfully!")
        print("Output: Launcher/dist/launcher.exe")
        return True
    except subprocess.CalledProcessError:
        print("\n❌ Build failed")
        return False


def main():
    """Main setup assistant"""
    os.chdir(Path(__file__).parent)
    
    print_header()
    
    # Auto-check on startup
    print("Quick system check...")
    print()
    check_python_version()
    check_java()
    check_launcher_script()
    check_dependencies()
    
    # Main menu loop
    while True:
        choice = menu()
        
        if choice == "0":
            print("\nGoodbye! 👋")
            break
        
        elif choice == "1":
            print("\n" + "=" * 70)
            print("System Requirements Check")
            print("=" * 70)
            print()
            check_python_version()
            print()
            check_java()
            print()
            check_dependencies()
            print()
            check_launcher_script()
        
        elif choice == "2":
            print("\n" + "=" * 70)
            print("Installing Dependencies")
            print("=" * 70)
            print()
            install_dependencies()
        
        elif choice == "3":
            print("\n" + "=" * 70)
            print("Creating Configuration")
            print("=" * 70)
            print()
            setup_directories()
            print()
            create_config()
        
        elif choice == "4":
            print("\n" + "=" * 70)
            print("Generating Icon")
            print("=" * 70)
            print()
            generate_icon()
        
        elif choice == "5":
            print("\n" + "=" * 70)
            print("Launcher - Development Mode")
            print("=" * 70)
            print()
            run_launcher()
        
        elif choice == "6":
            print("\n" + "=" * 70)
            print("Building Executable")
            print("=" * 70)
            print()
            build_executable()
        
        else:
            print("Invalid option. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user. Goodbye! 👋")
        sys.exit(0)
