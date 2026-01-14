# Custom Minecraft Launcher - Complete Setup Guide

A modern, feature-rich Minecraft launcher built with Python and Tkinter. Launch your favorite Minecraft versions with ease!

## Features

✨ **Modern Dark UI** - Clean, professional interface with dark theme
🎮 **Version Management** - Select from multiple installed Minecraft versions
👤 **Offline Mode** - Play with any username (offline/cracked support)
🎛️ **Memory Settings** - Configure minimum and maximum RAM allocation
☕ **Auto Java Detection** - Automatically finds bundled or system Java
📝 **Console Logging** - Real-time game output and error logging
⚡ **Portable** - Single EXE file, no installation required
🛡️ **Stability** - Crash logs and error handling

## System Requirements

- **OS**: Windows 7 or later (64-bit recommended)
- **Python**: 3.10+ (for development/building only)
- **RAM**: Minimum 1 GB free (depending on game settings)
- **Disk Space**: ~500 MB for launcher + game files

## Quick Start

### Option 1: Use Pre-built EXE (Easiest)
```bash
cd Launcher/dist/
launcher.exe
```

### Option 2: Build from Source

**Prerequisites:**
```bash
# Install Python 3.10+
pip install -r requirements.txt
```

**Build on Windows:**
```bash
# Using batch script (recommended)
build.bat

# Or manual build
python create_icon.py
python build.py
```

Output: `Launcher/dist/launcher.exe`

## Project Structure

```
CityKing-launcher/
├── Launcher/
│   ├── launcher.exe          # Built executable (after build)
│   ├── launcher.py           # Main application
│   ├── config.json           # User settings
│   ├── accounts.json         # Saved accounts
│   │
│   ├── runtime/
│   │   └── java/
│   │       └── bin/
│   │           └── javaw.exe    # Optional: bundled Java
│   │
│   ├── assets/               # Game assets
│   ├── libraries/            # Minecraft libraries
│   ├── versions/             # Game versions folder
│   │   └── {version}/
│   │       ├── {version}.jar
│   │       └── {version}.json
│   ├── mods/                 # Mod files
│   ├── logs/                 # Crash logs
│   └── dist/
│       └── launcher.exe      # Final executable
│
├── build.py                  # PyInstaller build script
├── build.bat                 # Windows batch build script
├── create_icon.py            # Icon generator
└── requirements.txt          # Python dependencies
```

## Configuration Files

### config.json
Automatically saved when you launch the game:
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

### accounts.json
Saved account profiles for quick switching:
```json
[
    {
        "username": "Player1",
        "lastPlayed": null,
        "favorite": false
    }
]
```

## How to Use the Launcher

1. **Enter Username**: Type a username (offline/cracked mode supported)
2. **Select Version**: Choose from available Minecraft versions
3. **Set Memory**: Configure minimum and maximum RAM allocation
4. **Review Java Status**: Verify bundled or system Java is detected
5. **Launch**: Click "▶ LAUNCH" button
6. **Monitor Console**: Watch real-time launch progress

## Setting Up Game Versions

### Step 1: Create Version Folder
```bash
mkdir Launcher/versions/1.20.1
```

### Step 2: Add Game Files
Place inside `Launcher/versions/1.20.1/`:
- `1.20.1.jar` - Game JAR file
- `1.20.1.json` - Version manifest

### Step 3: Create Version JSON
Example `Launcher/versions/1.20.1/1.20.1.json`:
```json
{
    "id": "1.20.1",
    "time": "2023-06-07T14:00:00+00:00",
    "releaseTime": "2023-06-07T14:00:00+00:00",
    "type": "release",
    "minecraftArguments": "--username ${auth_player_name} --version ${version_name}",
    "mainClass": "net.minecraft.client.main.Main",
    "libraries": []
}
```

### Step 4: Add Dependencies (Optional)
- **Assets**: Extract to `Launcher/assets/`
- **Libraries**: Place JAR files in `Launcher/libraries/`

## Java Installation & Configuration

### Automatic Detection

The launcher checks these locations in order:
1. ✓ Bundled Java: `Launcher/runtime/java/bin/javaw.exe`
2. ✓ System Java: Windows PATH environment variable

### Install Bundled Java (Recommended)

1. Download Java from:
   - [Adoptium (Recommended)](https://adoptium.net/) - Free LTS versions
   - [Oracle Java](https://www.oracle.com/java/technologies/downloads/) - Latest versions
   - Choose JDK 8 or 17+

2. Extract to bundled location:
   ```
   Launcher/runtime/java/bin/javaw.exe
   ```

3. Launcher auto-detects on next run

### Fallback to System Java

If bundled Java not found, the launcher uses system Java:
```bash
where javaw.exe
```

## Console Output & Logging

### Console Colors
- 🟢 **Green**: Success messages
- 🟡 **Orange**: Warnings
- 🔴 **Red**: Errors
- 🔵 **Blue**: Info messages

### Log Files
Location: `Launcher/logs/error.log`

Sample output:
```
[14:32:15] Launcher initialized successfully
[14:32:18] Starting Minecraft...
[14:32:19] Using Java: C:\...\javaw.exe
[14:32:20] Loaded version: 1.20.1
[14:32:21] Launching with 2048MB RAM
[14:32:22] Minecraft window opening...
[14:32:22] Minecraft process started (PID: 12345)
```

## Customization

### Change Colors

Edit `Launcher/launcher.py` and modify these lines:
```python
self.bg_color = "#1e1e1e"        # Dark background
self.fg_color = "#ffffff"        # White text
self.accent_color = "#2d5a2d"    # Green accents
self.button_color = "#2d7a2d"    # Green buttons
self.error_color = "#a82020"     # Red errors
```

### Change Icon

1. Create custom 256x256 icon
2. Place at: `Launcher/assets/launcher_icon.ico`
3. Rebuild: `build.bat`

### Modify UI Elements

Edit `launcher.py`:
- Window size: `self.root.geometry("600x700")`
- Title: `self.root.title("Custom Minecraft Launcher")`
- Font sizes: Modify font tuples like `("Arial", 13, "bold")`

## Performance Tuning

### RAM Configuration
```
Vanilla Minecraft:
- Min RAM: 512 MB
- Max RAM: 1024-2048 MB

Modded Minecraft:
- Min RAM: 1024 MB
- Max RAM: 3072-4096 MB (4+ GB mods)

High-End Mods:
- Min RAM: 2048 MB
- Max RAM: 8192 MB or more
```

### JVM Optimization

The launcher includes G1GC settings for optimal performance:
```
-XX:+UnlockExperimentalVMOptions
-XX:G1NewGenSize=20%
-XX:G1MaxNewGenPercent=30%
-XX:G1HeapRegionSize=16M
-XX:InitiatingHeapOccupancyPercent=15
-XX:MaxGCPauseMillis=200
-XX:+UseG1GC
```

## Troubleshooting

### Issue: "Java not found"
**Cause**: Java not installed or not in PATH

**Solution**:
1. Install Java 8+ from https://adoptium.net/
2. Or place Java in: `Launcher/runtime/java/bin/javaw.exe`
3. Restart launcher

### Issue: "Version JSON not found"
**Cause**: Missing version manifest file

**Solution**:
1. Verify folder: `Launcher/versions/{version}/`
2. Check file: `Launcher/versions/{version}/{version}.json`
3. Ensure JSON is valid (use JSON validator)

### Issue: "Game won't launch"
**Cause**: Multiple possible causes

**Solution**:
1. Check console output for errors
2. Review `Launcher/logs/error.log`
3. Verify all required files exist
4. Try with different RAM settings
5. Ensure Java is working: `javaw.exe -version`

### Issue: "No versions found"
**Cause**: Version folder is empty

**Solution**:
1. Create: `Launcher/versions/1.20.1/`
2. Add: `1.20.1.jar` and `1.20.1.json`
3. Restart launcher

### Issue: "High RAM usage"
**Cause**: Max RAM set too high

**Solution**:
1. Reduce Maximum RAM setting
2. Close other applications
3. Check Windows Task Manager for memory usage

### Issue: Game closes immediately
**Cause**: Missing libraries or corrupted files

**Solution**:
1. Check `Launcher/logs/error.log`
2. Verify all JAR files are intact
3. Reinstall game version
4. Check available disk space

## Building the Executable

### Full Build Process

```bash
# 1. Navigate to project
cd CityKing-launcher

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create icon (optional)
python create_icon.py

# 4. Build executable (choose one)
# Option A: Using batch script (Windows)
build.bat

# Option B: Manual Python build
python build.py
```

### Build Output

```
Launcher/
├── launcher.exe          # Final portable executable
├── build/                # Build files
├── dist/
│   ├── launcher.exe      # Built EXE (also at root)
│   ├── launcher/         # Application files
│   └── _internal/        # Dependencies
└── launcher.spec         # PyInstaller spec file
```

### Distributing the Launcher

1. **Single EXE Distribution**:
   ```bash
   # Copy only the EXE
   Launcher/dist/launcher.exe → Your distribution folder
   ```

2. **With Game Files**:
   ```bash
   Launcher/
   ├── launcher.exe
   ├── versions/
   ├── assets/
   └── libraries/
   ```

3. **Portable Installation**:
   - No installation required
   - Run directly from USB drive or folder
   - Settings saved locally in config.json

## Development Guide

### Running in Development Mode

```bash
# Run launcher without building EXE
python Launcher/launcher.py
```

### Code Structure

**Main Components**:
- `MinecraftLauncher` class: Main application
- `setup_ui()`: Create GUI elements
- `launch_minecraft()`: Handle launch logic
- `_launch_thread()`: Execute in separate thread
- `get_java_executable()`: Find Java
- `validate_launch()`: Pre-launch checks

### Adding Features

**Example: Add Settings Dialog**

```python
def open_settings(self):
    """Open settings window"""
    settings_window = tk.Toplevel(self.root)
    settings_window.title("Settings")
    # Add settings UI here
```

### Debugging

Enable console output for debugging:
```python
# Modify launcher.py, change startupinfo:
# Remove this line:
startupinfo.wShowWindow = subprocess.SW_HIDE

# Console window will appear, showing game output
```

## Requirements

### System Requirements
- Windows 7 or later (64-bit)
- 1 GB RAM free
- 500 MB disk space

### Software Requirements
- Python 3.10+ (for development only)
- Java 8+ (for running Minecraft)

### Python Dependencies
```
Tkinter (built-in)
PyInstaller>=6.0 (build only)
Pillow>=10.0 (icon generation)
```

## Security & Safety

**What the launcher does:**
- ✓ Reads local configuration files
- ✓ Launches Java/Minecraft processes
- ✓ Writes log files
- ✓ Uses no external network calls (offline mode)

**What the launcher does NOT do:**
- ✗ Collect personal data
- ✗ Phone home or send data
- ✗ Require internet connection
- ✗ Access files outside launcher directory

## Known Limitations

- Windows-only (no Linux/Mac support)
- Offline mode only (no Microsoft login)
- No built-in mod installer
- No launcher updates automatic
- No cloud save sync

## Future Enhancements

Planned features:
- [ ] Settings UI for JVM arguments
- [ ] Mod installer integration
- [ ] Auto Java download
- [ ] Profile switching UI
- [ ] News feed
- [ ] Theme selector
- [ ] Fabric/Forge loader support
- [ ] Update checker

## Support & Help

**For issues:**
1. Check troubleshooting section above
2. Review `Launcher/logs/error.log`
3. Verify file structure and paths
4. Check Java installation

**Getting Java:**
- https://adoptium.net/ (recommended)
- https://www.oracle.com/java/

**Minecraft Resources:**
- https://minecraft.net/
- https://launcher.mojang.com/

## License

This project is for personal use only.

Minecraft is owned and operated by Mojang Studios.

## Credits & Technologies

**Built with:**
- **Python 3.10+** - Programming language
- **Tkinter** - GUI framework (built-in)
- **PyInstaller** - EXE builder
- **Pillow** - Image processing
- **Subprocess** - Process management

---

**Ready to launch Minecraft? Download launcher.exe or build it yourself!** 🎮

