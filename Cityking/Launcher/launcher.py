"""
Custom Minecraft Launcher
A modern, feature-rich Minecraft launcher built with Python and Tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
import sys
import subprocess
import threading
from pathlib import Path
from datetime import datetime
import traceback


class MinecraftLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("Custom Minecraft Launcher")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        # Set dark theme colors
        self.bg_color = "#1e1e1e"
        self.fg_color = "#ffffff"
        self.accent_color = "#2d5a2d"
        self.button_color = "#2d7a2d"
        self.error_color = "#a82020"
        
        self.root.configure(bg=self.bg_color)
        
        # Paths
        self.launcher_dir = Path(__file__).parent
        self.java_path = self.launcher_dir / "runtime" / "java" / "bin" / "javaw.exe"
        self.versions_dir = self.launcher_dir / "versions"
        self.config_file = self.launcher_dir / "config.json"
        self.accounts_file = self.launcher_dir / "accounts.json"
        self.logs_dir = self.launcher_dir / "logs"
        
        # Create logs directory if not exists
        self.logs_dir.mkdir(exist_ok=True)
        
        # Load configuration
        self.config = self.load_config()
        self.accounts = self.load_accounts()
        
        # Setup GUI
        self.setup_ui()
        
    def load_config(self):
        """Load configuration from config.json"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                self.log_error(f"Failed to load config: {e}")
                return {}
        return {"username": "", "minRam": 512, "maxRam": 2048, "version": ""}
    
    def load_accounts(self):
        """Load accounts from accounts.json"""
        if self.accounts_file.exists():
            try:
                with open(self.accounts_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                self.log_error(f"Failed to load accounts: {e}")
                return []
        return []
    
    def save_config(self):
        """Save configuration to config.json"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            self.log_error(f"Failed to save config: {e}")
    
    def save_accounts(self):
        """Save accounts to accounts.json"""
        try:
            with open(self.accounts_file, 'w') as f:
                json.dump(self.accounts, f, indent=4)
        except Exception as e:
            self.log_error(f"Failed to save accounts: {e}")
    
    def setup_ui(self):
        """Setup the user interface"""
        # Create main frame with padding
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(
            main_frame, 
            text="Custom Minecraft Launcher",
            font=("Arial", 18, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(0, 20))
        
        # Username Section
        username_frame = self.create_labeled_frame(main_frame, "Username")
        self.username_var = tk.StringVar(value=self.config.get("username", ""))
        self.username_entry = tk.Entry(
            username_frame,
            textvariable=self.username_var,
            font=("Arial", 11),
            bg="#2d2d2d",
            fg=self.fg_color,
            insertbackground=self.fg_color,
            relief=tk.FLAT,
            bd=1
        )
        self.username_entry.pack(fill=tk.X, ipady=5)
        
        # Version Section
        version_frame = self.create_labeled_frame(main_frame, "Game Version")
        self.version_var = tk.StringVar(value=self.config.get("version", ""))
        
        versions = self.get_available_versions()
        if not versions:
            versions = ["No versions found"]
        
        self.version_combo = ttk.Combobox(
            version_frame,
            textvariable=self.version_var,
            values=versions,
            state="readonly",
            font=("Arial", 11)
        )
        self.version_combo.pack(fill=tk.X, ipady=5)
        
        # Style the combobox for dark theme
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TCombobox',
                       fieldbackground="#2d2d2d",
                       background="#2d2d2d",
                       foreground=self.fg_color,
                       borderwidth=1)
        style.map('TCombobox', fieldbackground=[('readonly', '#2d2d2d')])
        
        # RAM Section
        ram_frame = tk.Frame(main_frame, bg=self.bg_color)
        ram_frame.pack(fill=tk.X, pady=10)
        
        ram_label = tk.Label(
            ram_frame,
            text="Memory Settings",
            font=("Arial", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        ram_label.pack(anchor=tk.W)
        
        # Min RAM
        min_ram_frame = tk.Frame(ram_frame, bg=self.bg_color)
        min_ram_frame.pack(fill=tk.X, pady=(5, 2))
        
        tk.Label(min_ram_frame, text="Minimum RAM:", bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT)
        self.min_ram_var = tk.IntVar(value=self.config.get("minRam", 512))
        self.min_ram_spin = tk.Spinbox(
            min_ram_frame,
            from_=256,
            to=8192,
            textvariable=self.min_ram_var,
            width=8,
            bg="#2d2d2d",
            fg=self.fg_color,
            insertbackground=self.fg_color
        )
        self.min_ram_spin.pack(side=tk.RIGHT)
        tk.Label(min_ram_frame, text="MB", bg=self.bg_color, fg=self.fg_color).pack(side=tk.RIGHT, padx=5)
        
        # Max RAM
        max_ram_frame = tk.Frame(ram_frame, bg=self.bg_color)
        max_ram_frame.pack(fill=tk.X, pady=(2, 5))
        
        tk.Label(max_ram_frame, text="Maximum RAM:", bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT)
        self.max_ram_var = tk.IntVar(value=self.config.get("maxRam", 2048))
        self.max_ram_spin = tk.Spinbox(
            max_ram_frame,
            from_=256,
            to=16384,
            textvariable=self.max_ram_var,
            width=8,
            bg="#2d2d2d",
            fg=self.fg_color,
            insertbackground=self.fg_color
        )
        self.max_ram_spin.pack(side=tk.RIGHT)
        tk.Label(max_ram_frame, text="MB", bg=self.bg_color, fg=self.fg_color).pack(side=tk.RIGHT, padx=5)
        
        # Java Status
        java_frame = tk.Frame(main_frame, bg=self.bg_color)
        java_frame.pack(fill=tk.X, pady=10)
        
        java_status = "✓ Bundled Java Found" if self.java_path.exists() else "⚠ Using System Java"
        java_color = self.accent_color if self.java_path.exists() else "#d4a574"
        
        tk.Label(
            java_frame,
            text=f"Java: {java_status}",
            font=("Arial", 9),
            bg=self.bg_color,
            fg=java_color
        ).pack(anchor=tk.W)
        
        # Launch Button
        launch_btn = tk.Button(
            main_frame,
            text="▶ LAUNCH",
            font=("Arial", 13, "bold"),
            bg=self.button_color,
            fg=self.fg_color,
            activebackground=self.accent_color,
            activeforeground=self.fg_color,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            command=self.launch_minecraft,
            padx=20,
            pady=10
        )
        launch_btn.pack(fill=tk.X, pady=10)
        
        # Console/Log Section
        log_label = tk.Label(
            main_frame,
            text="Console Output",
            font=("Arial", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        log_label.pack(anchor=tk.W, pady=(10, 5))
        
        self.console = scrolledtext.ScrolledText(
            main_frame,
            height=10,
            width=70,
            bg="#0d0d0d",
            fg="#00ff00",
            font=("Courier", 9),
            relief=tk.FLAT,
            bd=1,
            wrap=tk.WORD
        )
        self.console.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for colors
        self.console.tag_configure("error", foreground="#ff6b6b")
        self.console.tag_configure("warning", foreground="#ffb84d")
        self.console.tag_configure("success", foreground="#51cf66")
        self.console.tag_configure("info", foreground="#4dabf7")
        
        self.log_message("Launcher initialized successfully", "success")
        self.log_message(f"Game directory: {self.launcher_dir}", "info")
    
    def create_labeled_frame(self, parent, label_text):
        """Create a labeled frame"""
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(fill=tk.X, pady=10)
        
        label = tk.Label(
            frame,
            text=label_text,
            font=("Arial", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        content_frame = tk.Frame(frame, bg=self.bg_color)
        content_frame.pack(fill=tk.X)
        
        return content_frame
    
    def get_available_versions(self):
        """Get list of available Minecraft versions"""
        versions = []
        if self.versions_dir.exists():
            for item in self.versions_dir.iterdir():
                if item.is_dir():
                    versions.append(item.name)
        return sorted(versions)
    
    def log_message(self, message, level="info"):
        """Log a message to the console"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        formatted_msg = f"[{timestamp}] {message}\n"
        
        tag = level if level in ["error", "warning", "success", "info"] else "info"
        self.console.insert(tk.END, formatted_msg, tag)
        self.console.see(tk.END)
        self.root.update()
    
    def log_error(self, message):
        """Log an error message"""
        self.log_message(message, "error")
        with open(self.logs_dir / "error.log", 'a') as f:
            f.write(f"[{datetime.now().isoformat()}] {message}\n")
    
    def validate_launch(self):
        """Validate before launch"""
        username = self.username_var.get().strip()
        version = self.version_var.get()
        min_ram = self.min_ram_var.get()
        max_ram = self.max_ram_var.get()
        
        if not username:
            messagebox.showerror("Error", "Please enter a username")
            return False
        
        if not version or version == "No versions found":
            messagebox.showerror("Error", "Please select a valid Minecraft version")
            return False
        
        if min_ram > max_ram:
            messagebox.showerror("Error", "Minimum RAM cannot exceed Maximum RAM")
            return False
        
        version_json = self.versions_dir / version / f"{version}.json"
        if not version_json.exists():
            messagebox.showerror("Error", f"Version JSON not found: {version_json}")
            return False
        
        return True
    
    def get_java_executable(self):
        """Get Java executable path, fallback to system Java"""
        if self.java_path.exists():
            return str(self.java_path)
        
        # Fallback to system Java
        try:
            result = subprocess.run(['where', 'javaw.exe'], capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout.strip().split('\n')[0]
        except:
            pass
        
        try:
            result = subprocess.run(['where', 'java.exe'], capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout.strip().split('\n')[0]
        except:
            pass
        
        return None
    
    def launch_minecraft(self):
        """Launch Minecraft"""
        if not self.validate_launch():
            return
        
        # Save settings
        self.config["username"] = self.username_var.get()
        self.config["minRam"] = self.min_ram_var.get()
        self.config["maxRam"] = self.max_ram_var.get()
        self.config["version"] = self.version_var.get()
        self.save_config()
        
        # Launch in separate thread
        thread = threading.Thread(target=self._launch_thread)
        thread.daemon = True
        thread.start()
    
    def _launch_thread(self):
        """Launch Minecraft in separate thread"""
        try:
            self.log_message("Starting Minecraft...", "info")
            
            version = self.version_var.get()
            username = self.username_var.get()
            min_ram = self.min_ram_var.get()
            max_ram = self.max_ram_var.get()
            
            # Get Java executable
            java_exe = self.get_java_executable()
            if not java_exe:
                self.log_error("Java executable not found. Please install Java or place it in runtime/java/bin/javaw.exe")
                messagebox.showerror("Error", "Java not found. Cannot launch Minecraft.")
                return
            
            self.log_message(f"Using Java: {java_exe}", "info")
            
            # Load version JSON
            version_json_path = self.versions_dir / version / f"{version}.json"
            with open(version_json_path, 'r') as f:
                version_data = json.load(f)
            
            self.log_message(f"Loaded version: {version}", "success")
            
            # Build JVM arguments
            jvm_args = [
                f"-Xms{min_ram}M",
                f"-Xmx{max_ram}M",
                "-XX:+UnlockExperimentalVMOptions",
                "-XX:G1NewGenSize=20%",
                "-XX:G1MaxNewGenPercent=30",
                "-XX:G1HeapRegionSize=16M",
                "-XX:G1ReservePercent=20",
                "-XX:InitiatingHeapOccupancyPercent=15",
                "-XX:MaxGCPauseMillis=200",
                "-XX:MaxTenuringThreshold=1",
                "-XX:+UseG1GC",
                "-Dfml.ignorePatchDiscrepancies=true",
                "-Dfml.ignoreInvalidMinecraftCertificates=true",
                f"-Duser.home={self.launcher_dir}",
                f"-Djava.library.path={self.launcher_dir / 'natives'}"
            ]
            
            # Get main class and classpath from version JSON
            main_class = version_data.get("mainClass", "net.minecraft.client.main.Main")
            
            # Build classpath (simplified - in real scenario, parse from version JSON)
            classpath_libs = []
            libraries_dir = self.launcher_dir / "libraries"
            if libraries_dir.exists():
                for lib in libraries_dir.glob("**/*.jar"):
                    classpath_libs.append(str(lib))
            
            # Add game jar
            game_jar = self.versions_dir / version / f"{version}.jar"
            if game_jar.exists():
                classpath_libs.append(str(game_jar))
            
            classpath = ";".join(classpath_libs) if classpath_libs else str(game_jar)
            
            # Build game arguments
            game_args = [
                "--username", username,
                "--version", version,
                "--gameDir", str(self.launcher_dir),
                "--assetsDir", str(self.launcher_dir / "assets"),
                "--assetIndex", version,
                "--uuid", "00000000000000000000000000000000",
                "--accessToken", "00000000000000000000000000000000",
                "--clientId", "00000000000000000000000000000000",
                "--xuid", "00000000000000000000000000000000",
                "--userType", "legacy",
                "--versionType", "release"
            ]
            
            # Build final command
            cmd = [java_exe] + jvm_args + ["-cp", classpath, main_class] + game_args
            
            self.log_message(f"Launching with {max_ram}MB RAM", "info")
            self.log_message("Minecraft window opening...", "success")
            
            # Launch without console window (Windows specific)
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE
            
            process = subprocess.Popen(
                cmd,
                cwd=str(self.launcher_dir),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                startupinfo=startupinfo
            )
            
            self.log_message(f"Minecraft process started (PID: {process.pid})", "success")
            
            # Wait for process to finish
            return_code = process.wait()
            if return_code == 0:
                self.log_message("Minecraft closed successfully", "success")
            else:
                self.log_message(f"Minecraft exited with code {return_code}", "warning")
        
        except Exception as e:
            error_msg = f"Launch failed: {str(e)}\n{traceback.format_exc()}"
            self.log_error(error_msg)
            messagebox.showerror("Launch Error", f"Failed to launch Minecraft:\n{str(e)}")


def main():
    """Main entry point"""
    root = tk.Tk()
    launcher = MinecraftLauncher(root)
    root.mainloop()


if __name__ == "__main__":
    main()
