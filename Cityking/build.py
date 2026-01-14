#!/usr/bin/env python3
"""
PyInstaller build script for Custom Minecraft Launcher
Builds a one-file executable for Windows
"""

import PyInstaller.__main__
import sys
from pathlib import Path

def build():
    """Build the launcher executable"""
    launcher_dir = Path(__file__).parent / "Launcher"
    launcher_script = launcher_dir / "launcher.py"
    icon_path = launcher_dir / "assets" / "launcher_icon.ico"
    
    print("=" * 60)
    print("Custom Minecraft Launcher - Build Script")
    print("=" * 60)
    
    args = [
        str(launcher_script),
        '--name=launcher',
        '--onefile',
        '--windowed',  # No console window
        '--add-data', f'{launcher_dir}/config.json:.',
        '--add-data', f'{launcher_dir}/accounts.json:.',
        '--add-data', f'{launcher_dir}/runtime:runtime',
        '--add-data', f'{launcher_dir}/versions:versions',
        '--add-data', f'{launcher_dir}/assets:assets',
        '--add-data', f'{launcher_dir}/libraries:libraries',
        '--add-data', f'{launcher_dir}/mods:mods',
        '--add-data', f'{launcher_dir}/logs:logs',
        f'--distpath={launcher_dir}/dist',
        f'--buildpath={launcher_dir}/build',
        f'--specpath={launcher_dir}',
        '--clean',
    ]
    
    # Add icon if it exists
    if icon_path.exists():
        args.append(f'--icon={icon_path}')
        print(f"✓ Icon found: {icon_path}")
    else:
        print(f"⚠ Icon not found: {icon_path} (optional)")
    
    print("\nBuilding launcher...")
    print("Command: pyinstaller " + " ".join(args))
    print("-" * 60)
    
    try:
        PyInstaller.__main__.run(args)
        exe_path = launcher_dir / "dist" / "launcher.exe"
        if exe_path.exists():
            print("-" * 60)
            print(f"✓ Build successful!")
            print(f"✓ Executable: {exe_path}")
            print(f"✓ File size: {exe_path.stat().st_size / (1024*1024):.2f} MB")
            return 0
        else:
            print("✗ Build failed: EXE not found")
            return 1
    except Exception as e:
        print(f"✗ Build error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(build())
