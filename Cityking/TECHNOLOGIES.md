# Technologies & Dependencies

## Core Technologies

### Python
- **Version**: 3.10+
- **Purpose**: Application language
- **Reason**: Cross-platform, easy to build, great library support

### Tkinter
- **Version**: Built-in with Python 3.10+
- **Purpose**: GUI framework
- **Features Used**:
  - tk.Tk() - Main window
  - tk.Frame() - Layout containers
  - tk.Label() - Text labels
  - tk.Entry() - Text input
  - tk.Button() - Clickable buttons
  - tk.Spinbox() - Numeric input
  - ttk.Combobox() - Dropdown selector
  - scrolledtext.ScrolledText() - Scrollable text area
  - tk.Toplevel() - Dialog windows
  - messagebox - Error/info popups

## Python Standard Library

### Used Modules
```python
tkinter              # GUI framework
tkinter.ttk         # Modern widgets
tkinter.scrolledtext # Scrollable text widget
tkinter.messagebox  # Dialog boxes
json                # Configuration storage
os                  # File operations
sys                 # System information
subprocess          # Process launching
threading           # Non-blocking operations
pathlib             # Path handling
datetime            # Timestamps
traceback           # Error details
```

## Build & Packaging

### PyInstaller
- **Version**: 6.0+
- **Purpose**: Convert Python to Windows EXE
- **Used For**:
  - Creating standalone executable
  - Bundling assets and dependencies
  - Removing console window
  - Icon bundling
  - Spec file generation

### Pillow (PIL)
- **Version**: 10.0+
- **Purpose**: Image processing
- **Used For**:
  - Creating launcher icon
  - ICO format generation
  - Drawing on images

## Optional Dependencies

### Requests (Future)
- **Version**: 2.31+
- **Purpose**: HTTP requests
- **Planned For**: Update checking

## System Integration

### Windows-Specific
- `where` command - Java discovery
- `javaw.exe` - Java runtime (windowed)
- `java.exe` - Java runtime (fallback)
- Process STARTUPINFO - Hide console windows
- subprocess.Popen() - Launch games

### File Formats
- JSON - Configuration files
- JAR - Game and library files
- ICO - Application icon
- TXT - Logging

## Development Tools

### Scripts Included
1. **launcher.py** (~550 lines)
   - Main application
   - Tkinter GUI
   - Game launching logic

2. **build.py** (~70 lines)
   - PyInstaller wrapper
   - Automation script
   - Build configuration

3. **create_icon.py** (~40 lines)
   - Icon generation
   - Uses Pillow

4. **setup_assistant.py** (~250 lines)
   - Interactive setup menu
   - System checks
   - Dependency management

## Configuration & Data

### File Formats
- **config.json**: User settings (JSON)
- **accounts.json**: Account profiles (JSON)
- **{version}.json**: Version manifest (JSON)

### Directory Structure
```
Launcher/
├── launcher.py          # Python source
├── config.json          # User settings
├── accounts.json        # Account data
├── launcher.spec        # PyInstaller config (generated)
├── versions/            # Game versions
├── assets/              # Game assets
├── libraries/           # Dependencies
├── mods/                # Mod files
├── logs/                # Error logs
├── runtime/             # Java runtime (optional)
├── build/               # Build artifacts (generated)
└── dist/                # Distribution output
    └── launcher.exe     # Final executable
```

## Performance Considerations

### Memory
- Tkinter base: ~30-50 MB
- Python runtime: ~20-30 MB
- Game: Configurable (512 MB - 16 GB)
- Total overhead: ~80-120 MB for EXE

### Optimization
- **G1GC Garbage Collector**: Low pause times
- **Threading**: Non-blocking UI
- **Subprocess**: Clean process separation
- **Event-driven**: Responsive interface

## Compatibility

### Operating System
- Windows 7, 8, 8.1, 10, 11
- 64-bit recommended
- 32-bit supported (may need memory tweaks)

### Python Support
- 3.10 (minimum)
- 3.11 (recommended)
- 3.12+ (compatible)

### Java Versions
- Java 8 LTS (Minecraft 1.12-1.16)
- Java 11 (Minecraft 1.17)
- Java 16-17 (Minecraft 1.18+)
- Java 21 LTS (Latest)

### Minecraft Versions
- Any version with:
  - version.jar file
  - version.json manifest
  - assets directory

## Network & Security

### Network Usage
- None required (offline mode only)
- No telemetry
- No update checking (optional feature)

### Permissions Required
- Read/write launcher directory
- Execute Java
- Create log files
- Read game files

## Command-Line Tools Used

### Python Tools
- `pip` - Package installation
- `python -m py_compile` - Syntax checking
- `python -m PyInstaller` - EXE building

### Windows Tools
- `where` - Find executables (Java detection)
- `python.exe` - Python interpreter

## Batch Files

### build.bat
- Checks Python version
- Installs dependencies
- Generates icon
- Builds EXE
- Reports success/failure

### QUICKSTART.bat
- Displays quick reference
- Shows file structure
- Lists available options
- Provides next steps

## Dependencies Summary

### Required (in requirements.txt)
```
PyInstaller>=6.0        # EXE builder
Pillow>=10.0           # Icon generation
```

### Built-in (no installation needed)
- tkinter (Python 3.10+)
- json
- os
- sys
- subprocess
- threading
- pathlib
- datetime
- traceback

### Optional (for future features)
- requests>=2.31 (update checking)

## Version Management

### Version JSON Structure
Required fields:
- `id`: Version identifier (e.g., "1.20.1")
- `mainClass`: Game main class
- `type`: "release" or "snapshot"

Optional fields:
- `libraries`: Dependency list
- `assetIndex`: Asset configuration
- `javaVersion`: Required Java version
- `downloads`: Download URLs

## Build Output

### Generated Files
- **launcher.exe**: Main executable (~80-120 MB)
- **launcher.spec**: PyInstaller configuration
- **build/**: Temporary build files
- **dist/**: Distribution folder with all files

### Distribution Package
For deployment:
- launcher.exe (can run standalone)
- versions/ folder (user-provided)
- assets/ folder (user-provided)
- config.json (auto-created on first run)

## Quality & Testing

### Code Quality
- PEP 8 compliant
- Comprehensive error handling
- Docstrings for functions
- Type hints where applicable

### Testing Performed
- Syntax validation with py_compile
- Manual testing of all features
- Error path testing
- UI responsiveness testing

## Future Enhancement Possibilities

### Libraries to Consider
- **wxPython**: Cross-platform GUI (if OS support expanded)
- **PyQt5**: Advanced UI features
- **requests**: Automatic updates
- **cryptography**: Secure credential storage
- **psutil**: System monitoring

### Alternative Build Tools
- **auto-py-to-exe**: GUI PyInstaller wrapper
- **cx_Freeze**: Cross-platform building
- **py2exe**: Windows-specific builder

## Troubleshooting Technical Issues

### Common Issues & Solutions

#### Python Not Found
- Solution: Add Python to PATH or use full path

#### pip Not Found
- Solution: Use `python -m pip` instead

#### PyInstaller Errors
- Solution: Update with `pip install --upgrade pyinstaller`

#### Icon Not Included
- Solution: Verify Pillow installed, run `create_icon.py`

#### EXE Too Large
- Solution: Normal - includes Python runtime
- Can be reduced with UPX compression (separate tool)

---

**Summary**: This project uses modern, stable Python technologies optimized for Windows game launching. All dependencies are actively maintained and widely used.
