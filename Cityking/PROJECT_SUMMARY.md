# Custom Minecraft Launcher - Project Summary

## 📋 Overview

**Custom Minecraft Launcher** is a modern, feature-rich Minecraft launcher built with Python and Tkinter. It provides a clean, dark-themed UI for launching multiple Minecraft versions with custom RAM settings, offline mode support, and automatic Java detection.

**Target**: Windows 7+ (64-bit recommended)
**License**: Personal use only
**Status**: Ready to build and use

## 🎯 Key Features

✅ **Modern Dark UI** - Professional Tkinter-based interface
✅ **Version Management** - Select from installed Minecraft versions
✅ **Username/Offline Mode** - Cracked/offline multiplayer support
✅ **Memory Control** - Configure min/max RAM allocation (256-16384 MB)
✅ **Auto Java Detection** - Bundled or system Java automatically detected
✅ **Live Console** - Color-coded console output (success, warning, error, info)
✅ **Crash Logging** - Automatic error logging to `/logs/error.log`
✅ **Config Saving** - Automatic settings persistence in `config.json`
✅ **Portable EXE** - Single file, no installation required
✅ **Windows-Optimized** - No console popup when launching game
✅ **Stability** - Comprehensive error handling and validation

## 📁 Project Structure

```
CityKing-launcher/
├── README.md                          # Original readme
├── SETUP_GUIDE.md                    # Comprehensive setup guide
├── requirements.txt                  # Python dependencies
├── build.py                          # PyInstaller build script
├── build.bat                         # Windows batch build helper
├── create_icon.py                    # Icon generator (uses Pillow)
├── setup_assistant.py                # Interactive setup helper
│
└── Launcher/
    ├── launcher.py                   # Main application (≈550 lines)
    ├── launcher.exe                  # Built executable (output after build)
    ├── config.json                   # User settings (auto-saved)
    ├── accounts.json                 # Account templates
    │
    ├── versions/
    │   └── 1.20.1/
    │       ├── 1.20.1.jar            # Game JAR (user provides)
    │       └── 1.20.1.json           # Version manifest (sample included)
    │
    ├── runtime/
    │   └── java/
    │       └── bin/
    │           └── javaw.exe         # Optional: bundled Java
    │
    ├── assets/                        # Game assets
    ├── libraries/                     # Game libraries/dependencies
    ├── mods/                         # Mod files directory
    ├── logs/                         # Crash logs directory
    │
    ├── build/                        # PyInstaller build files (generated)
    ├── dist/                         # Distribution folder (generated)
    │   └── launcher.exe              # Final portable executable
    │
    └── launcher.spec                 # PyInstaller spec file (generated)
```

## 🔧 Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Language | Python 3.10+ | Core application |
| GUI | Tkinter | User interface (built-in) |
| Console | ScrolledText | Real-time output display |
| Process Launch | Subprocess | Minecraft execution |
| File I/O | JSON | Configuration storage |
| Build Tool | PyInstaller | Create portable EXE |
| Icons | Pillow | Image processing |

## 📦 Dependencies

**Runtime** (Tkinter is built-in):
- Python 3.10+ standard library

**Build-time**:
```
PyInstaller>=6.0      # EXE builder
Pillow>=10.0         # Icon generation
```

**Optional**:
```
requests>=2.31       # Future update checking
```

## 🚀 Quick Start

### Using Pre-built EXE (Easiest)
```bash
Launcher/dist/launcher.exe
```

### Building from Source
```bash
# Install dependencies
pip install -r requirements.txt

# Build (Windows)
build.bat

# Or use setup assistant
python setup_assistant.py
```

Output: `Launcher/dist/launcher.exe`

## 💻 Core Components

### 1. **launcher.py** (≈550 lines)
Main application with:
- `MinecraftLauncher` class - Core application logic
- Tkinter GUI with dark theme
- Configuration management (load/save)
- Java detection (bundled → system)
- Version detection from `/versions` folder
- Launch validation and error handling
- Threading for non-blocking launch
- Console output with color tags
- Error logging

### 2. **build.py**
PyInstaller wrapper that:
- Bundles application into one-file EXE
- Includes all assets and config files
- Removes console window for clean launch
- Generates spec file for reproducible builds

### 3. **build.bat**
Windows batch helper that:
- Checks Python installation
- Installs missing dependencies
- Runs icon generator
- Executes build process
- Displays success/error messages

### 4. **create_icon.py**
Icon generator that:
- Creates 256x256 launcher icon
- Generates ICO format for Windows
- Uses Pillow for image processing
- Optional (can use custom icon)

### 5. **setup_assistant.py**
Interactive setup tool with menu for:
- Checking system requirements
- Installing dependencies
- Creating config files
- Generating icons
- Running launcher in dev mode
- Building executable

## ⚙️ Configuration

### config.json (Auto-saved)
```json
{
    "username": "Player",
    "minRam": 512,
    "maxRam": 2048,
    "version": "1.20.1",
    "javaPath": "auto",
    "checkUpdates": true,
    "theme": "dark"
}
```

### accounts.json (Optional)
```json
[
    {
        "username": "Player1",
        "lastPlayed": null,
        "favorite": false
    }
]
```

## 🎨 UI Colors

Dark theme optimized for extended play sessions:
```python
bg_color = "#1e1e1e"         # Background (very dark gray)
fg_color = "#ffffff"         # Text (white)
accent_color = "#2d5a2d"     # Accents (dark green)
button_color = "#2d7a2d"     # Buttons (medium green)
error_color = "#a82020"      # Errors (dark red)
```

Console colors:
- 🟢 Success: `#51cf66` (green)
- 🟡 Warning: `#ffb84d` (orange)
- 🔴 Error: `#ff6b6b` (red)
- 🔵 Info: `#4dabf7` (blue)

## 🔄 Launch Process

1. **Validation**
   - Check username entered
   - Verify version selected
   - Check RAM settings valid
   - Confirm version JSON exists

2. **Java Detection**
   - Check for `Launcher/runtime/java/bin/javaw.exe`
   - Fallback to system Java via `where javaw.exe`
   - Error if no Java found

3. **Configuration Load**
   - Read `versions/{version}/{version}.json`
   - Extract main class and settings

4. **JVM Arguments Build**
   - `-Xms{minRam}M` - Minimum heap
   - `-Xmx{maxRam}M` - Maximum heap
   - G1GC optimization flags
   - Game directory settings

5. **Minecraft Launch**
   - Build complete command line
   - Create process without console window
   - Monitor for exit code
   - Log results to console

6. **Post-Launch**
   - Save config to `config.json`
   - Monitor game process
   - Display exit status
   - Log any errors

## 📝 JVM Arguments

The launcher includes optimized G1GC (Garbage First Garbage Collector) for better performance:

```
-Xms{minRam}M                           # Minimum heap
-Xmx{maxRam}M                          # Maximum heap
-XX:+UnlockExperimentalVMOptions
-XX:G1NewGenSize=20%                   # New generation size
-XX:G1MaxNewGenPercent=30%             # Max new generation
-XX:G1HeapRegionSize=16M               # Region size
-XX:G1ReservePercent=20%               # Reserved memory
-XX:InitiatingHeapOccupancyPercent=15
-XX:MaxGCPauseMillis=200
-XX:MaxTenuringThreshold=1
-XX:+UseG1GC                           # Enable G1GC
-Dfml.ignorePatchDiscrepancies=true    # Forge compatibility
-Dfml.ignoreInvalidMinecraftCertificates=true
```

## 🔍 Java Detection Priority

1. **Bundled Java** (Recommended)
   - Location: `Launcher/runtime/java/bin/javaw.exe`
   - Isolated, no system dependency
   - Can include custom JVM args

2. **System Java** (Fallback)
   - Detected via Windows `where` command
   - Requires system installation
   - Uses default JVM settings

3. **Error State**
   - Show error popup
   - Log to `logs/error.log`
   - Prevent launch

## 📋 Version File Format

Each version folder requires a JSON manifest:

```json
{
    "id": "1.20.1",
    "mainClass": "net.minecraft.client.main.Main",
    "type": "release",
    "libraries": [
        // Dependency list (optional)
    ],
    "assetIndex": {
        // Asset configuration (optional)
    }
}
```

## 🛠️ Customization Guide

### Change Colors
Edit `launcher.py` lines 25-29:
```python
self.bg_color = "#1e1e1e"
self.fg_color = "#ffffff"
self.accent_color = "#2d5a2d"
self.button_color = "#2d7a2d"
self.error_color = "#a82020"
```

### Change Window Size
Edit `launcher.py` line 33:
```python
self.root.geometry("600x700")  # width x height
```

### Change Window Title
Edit `launcher.py` line 32:
```python
self.root.title("Custom Minecraft Launcher")
```

### Add Custom Icon
1. Create 256x256 PNG icon
2. Convert to ICO format
3. Place at: `Launcher/assets/launcher_icon.ico`
4. Rebuild with `build.bat`

### Modify Fonts
Edit font tuples in `setup_ui()`:
```python
font=("Arial", 13, "bold")  # (Family, Size, Style)
```

## 🐛 Error Handling

The launcher includes comprehensive error handling:

- **Path Validation**: Check all required files exist
- **Java Detection**: Fallback from bundled to system Java
- **Configuration**: Auto-create if missing
- **Launch Errors**: Show popup + log to file
- **Process Monitoring**: Capture exit codes
- **Logging**: All errors written to `logs/error.log`

## 📊 Performance

**Memory Usage**:
- Launcher itself: ≈50-100 MB (Python + Tkinter)
- Game RAM: Configured by user (512-8192 MB)

**JVM Optimization**:
- G1GC for low pause times
- Automatic young generation sizing
- Optimized heap region size (16 MB)
- Max GC pause target: 200ms

**Recommended RAM**:
- Vanilla: 1-2 GB
- Modded: 3-4 GB
- Heavy mods: 4-8 GB

## 🔐 Security Notes

The launcher:
- ✓ Works completely offline (no network calls)
- ✓ Only reads/writes local files
- ✓ No telemetry or data collection
- ✓ No authentication required
- ✓ Source code is visible and modifiable

Does NOT:
- ✗ Collect personal data
- ✗ Phone home
- ✗ Require internet
- ✗ Access files outside launcher directory

## 🐛 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Java not found | Install from adoptium.net or place in runtime/java/bin/ |
| Version not found | Verify versions/{version}/{version}.json exists |
| Game won't launch | Check console output, review logs/error.log |
| High RAM usage | Reduce max RAM setting, close other apps |
| Blank version list | Ensure versions folder has version subfolders |

## 📦 Distribution

### Single EXE
```bash
Launcher/dist/launcher.exe  # Standalone, ~80-120 MB
```

### With Game Files
```bash
Launcher/
├── launcher.exe
├── versions/
├── assets/
└── libraries/
```

### Portable USB
Copy entire `Launcher` folder to USB drive, run `launcher.exe`

## ⚙️ Build Process

```bash
# 1. Install dependencies
pip install PyInstaller Pillow

# 2. Generate icon (optional)
python create_icon.py

# 3. Create EXE
python build.py

# Output: Launcher/dist/launcher.exe
```

Build creates:
- `dist/launcher.exe` - Main executable (portable)
- `dist/launcher/` - Application files
- `build/` - Build artifacts
- `launcher.spec` - Build configuration

## 🚀 Deployment

### For End Users
1. Download `launcher.exe`
2. Place in Minecraft directory
3. Add game versions to `versions/` folder
4. Run `launcher.exe`

### For Developers
1. Clone repository
2. Install Python 3.10+
3. Run `build.bat` or `setup_assistant.py`
4. Customize colors and settings
5. Rebuild with modified `build.py`
6. Distribute `launcher.exe`

## 📈 Future Enhancements

Potential additions:
- [ ] Settings UI for advanced JVM arguments
- [ ] Mod installer integration
- [ ] Automatic Java download/installation
- [ ] Profile/account manager UI
- [ ] News feed from launcher
- [ ] Theme selector
- [ ] Forge/Fabric loader support
- [ ] Auto-update mechanism

## 📚 Resources

**Java**:
- https://adoptium.net/ (recommended, LTS)
- https://www.oracle.com/java/

**Minecraft**:
- https://minecraft.net/
- https://launcher.mojang.com/

**Python**:
- https://www.python.org/
- https://docs.python.org/3/

**PyInstaller**:
- https://pyinstaller.org/
- https://pyinstaller.readthedocs.io/

## 📄 License

This project is provided for personal use only.

Minecraft is owned and operated by Mojang Studios/Microsoft.

---

**Ready to launch? Build your EXE with `build.bat` or `setup_assistant.py`!** 🎮

