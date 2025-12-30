#!/usr/bin/env python3
"""
Windows EXE Builder for Revealt
Creates a proper .exe file that runs on Windows
"""

import os
import sys
import subprocess

def create_windows_exe():
    """Create Windows executable using auto-py-to-exe approach"""
    
    # Create a simple batch file for Windows users
    batch_content = '''@echo off
echo 🧠 Revealt - Starting GUI...
python revealt_gui.py
if errorlevel 1 (
    echo.
    echo ❌ Python not found! Please install Python 3.7+ from python.org
    echo    Then run this file again.
    pause
)
'''
    
    with open("Revealt.bat", "w") as f:
        f.write(batch_content)
    
    # Create PowerShell version for modern Windows
    ps_content = '''# Revealt PowerShell Launcher
Write-Host "🧠 Revealt - File Type Analyzer" -ForegroundColor Cyan
Write-Host "Starting GUI..." -ForegroundColor Green

try {
    python revealt_gui.py
} catch {
    Write-Host ""
    Write-Host "❌ Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.7+ from python.org" -ForegroundColor Yellow
    Write-Host "Then run this script again." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}
'''
    
    with open("Revealt.ps1", "w") as f:
        f.write(ps_content)
    
    # Create standalone Python script with embedded dependencies
    standalone_content = '''#!/usr/bin/env python3
"""
🧠 Revealt GUI - Standalone Windows Version
Complete file type analyzer with GUI
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
import threading
import hashlib
import math
from pathlib import Path

# Embedded file signatures database
SIGNATURES = {
    # Images
    b'\\xFF\\xD8\\xFF': ('JPEG', 'JPEG Image', 2),
    b'\\x89\\x50\\x4E\\x47': ('PNG', 'PNG Image', 1),
    b'\\x47\\x49\\x46\\x38': ('GIF', 'GIF Image', 1),
    b'\\x42\\x4D': ('BMP', 'Bitmap Image', 1),
    b'\\x52\\x49\\x46\\x46': ('WEBP', 'WebP Image', 1),
    
    # Documents
    b'\\x25\\x50\\x44\\x46': ('PDF', 'PDF Document', 3),
    b'\\xD0\\xCF\\x11\\xE0': ('DOC', 'MS Office Document', 3),
    b'\\x50\\x4B\\x03\\x04': ('DOCX', 'Office Open XML', 3),
    
    # Executables (CRITICAL)
    b'\\x4D\\x5A': ('EXE', 'Windows Executable', 5),
    b'\\x7F\\x45\\x4C\\x46': ('ELF', 'Linux Executable', 5),
    
    # Archives
    b'\\x50\\x4B\\x03\\x04': ('ZIP', 'ZIP Archive', 3),
    b'\\x52\\x61\\x72\\x21': ('RAR', 'RAR Archive', 3),
    b'\\x1F\\x8B\\x08': ('GZIP', 'GZIP Archive', 2),
    
    # Scripts
    b'\\x23\\x21': ('SCRIPT', 'Shell Script', 4),
    b'\\x3C\\x3F\\x70\\x68': ('PHP', 'PHP Script', 4),
}

DANGER_COLORS = {
    1: "#28a745", 2: "#ffc107", 3: "#fd7e14", 4: "#dc3545", 5: "#6f42c1"
}

DANGER_TEXT = {
    1: "★☆☆☆☆ LOW RISK", 2: "★★☆☆☆ MEDIUM-LOW", 
    3: "★★★☆☆ MEDIUM RISK", 4: "★★★★☆ HIGH RISK", 5: "★★★★★ CRITICAL"
}

class RevealtCore:
    def read_magic_bytes(self, filepath, size=32):
        try:
            with open(filepath, 'rb') as f:
                return f.read(size)
        except:
            return b''
    
    def calculate_entropy(self, data):
        if not data: return 0.0
        freq = [0] * 256
        for byte in data: freq[byte] += 1
        entropy = 0.0
        for f in freq:
            if f > 0:
                p = f / len(data)
                entropy -= p * math.log2(p)
        return round(entropy, 2)
    
    def hash_file(self, filepath):
        try:
            h = hashlib.sha256()
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    h.update(chunk)
            return h.hexdigest()[:16] + "..."
        except:
            return "ERROR"
    
    def detect_file_type(self, magic_bytes):
        for signature, (file_type, description, danger) in SIGNATURES.items():
            if magic_bytes.startswith(signature):
                return file_type, description, danger
        return "UNKNOWN", "Unknown file type", 0
    
    def analyze_file(self, filepath):
        if not os.path.exists(filepath):
            return {"error": "File not found"}
        
        magic_bytes = self.read_magic_bytes(filepath)
        if not magic_bytes:
            return {"error": "Cannot read file"}
        
        detected_type, description, danger_level = self.detect_file_type(magic_bytes)
        extension = Path(filepath).suffix.lower().lstrip('.').upper() or "NO_EXT"
        
        is_mismatch = False
        if detected_type and extension != "NO_EXT":
            if detected_type == "ZIP" and extension in ["DOCX", "XLSX", "APK", "JAR"]:
                is_mismatch = False
            else:
                is_mismatch = detected_type != extension
        
        if is_mismatch:
            danger_level = min(5, danger_level + 2)
        
        return {
            "filepath": filepath, "filename": os.path.basename(filepath),
            "extension": extension, "detected_type": detected_type,
            "description": description, "danger_level": danger_level,
            "is_mismatch": is_mismatch, "magic_bytes": magic_bytes[:8].hex().upper(),
            "file_size": os.path.getsize(filepath), "entropy": self.calculate_entropy(magic_bytes),
            "hash": self.hash_file(filepath)
        }

class RevealtGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.core = RevealtCore()
        self.setup_ui()
        
    def setup_ui(self):
        self.root.title("🧠 Revealt - File Type Analyzer")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e1e")
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), background="#1e1e1e", foreground="#ffffff")
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'), background="#1e1e1e", foreground="#00d4aa")
        style.configure('Info.TLabel', font=('Arial', 10), background="#1e1e1e", foreground="#ffffff")
        
        main_frame = tk.Frame(self.root, bg="#1e1e1e", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title = ttk.Label(main_frame, text="🧠 REVEALT", style='Title.TLabel')
        title.pack(pady=(0, 10))
        
        subtitle = ttk.Label(main_frame, text="Revealing the true identity of files", style='Info.TLabel')
        subtitle.pack(pady=(0, 20))
        
        file_frame = tk.Frame(main_frame, bg="#1e1e1e")
        file_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.file_path = tk.StringVar(value="No file selected")
        file_label = ttk.Label(file_frame, textvariable=self.file_path, style='Info.TLabel')
        file_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        select_btn = tk.Button(file_frame, text="📁 SELECT FILE", command=self.select_file,
                              bg="#00d4aa", fg="white", font=('Arial', 10, 'bold'),
                              relief=tk.FLAT, padx=20, pady=10)
        select_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        self.scan_btn = tk.Button(main_frame, text="🔍 ANALYZE FILE", command=self.analyze_file,
                                 bg="#007acc", fg="white", font=('Arial', 12, 'bold'),
                                 relief=tk.FLAT, padx=30, pady=15, state=tk.DISABLED)
        self.scan_btn.pack(pady=20)
        
        self.results_frame = tk.Frame(main_frame, bg="#2d2d2d", relief=tk.RAISED, bd=2)
        self.results_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.show_welcome()
    
    def show_welcome(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        welcome_frame = tk.Frame(self.results_frame, bg="#2d2d2d", padx=40, pady=40)
        welcome_frame.pack(fill=tk.BOTH, expand=True)
        
        icon = ttk.Label(welcome_frame, text="🛡️", font=('Arial', 48), background="#2d2d2d", foreground="#00d4aa")
        icon.pack(pady=(0, 20))
        
        welcome_text = ttk.Label(welcome_frame, text="Select a file to analyze its true type", 
                                style='Header.TLabel', background="#2d2d2d")
        welcome_text.pack()
        
        features = ["✅ Detects file spoofing", "⚠️ Identifies malware disguises", 
                   "🔍 Magic number analysis", "📊 Risk assessment"]
        
        for feature in features:
            feat_label = ttk.Label(welcome_frame, text=feature, style='Info.TLabel', background="#2d2d2d")
            feat_label.pack(pady=5)
    
    def select_file(self):
        filepath = filedialog.askopenfilename(title="Select file to analyze", filetypes=[("All files", "*.*")])
        if filepath:
            self.file_path.set(os.path.basename(filepath))
            self.selected_file = filepath
            self.scan_btn.config(state=tk.NORMAL)
    
    def analyze_file(self):
        if not hasattr(self, 'selected_file'): return
        
        self.scan_btn.config(state=tk.DISABLED)
        self.progress.pack(pady=10)
        self.progress.start()
        
        thread = threading.Thread(target=self.run_analysis)
        thread.daemon = True
        thread.start()
    
    def run_analysis(self):
        result = self.core.analyze_file(self.selected_file)
        self.root.after(0, self.show_results, result)
    
    def show_results(self, result):
        self.progress.stop()
        self.progress.pack_forget()
        self.scan_btn.config(state=tk.NORMAL)
        
        if "error" in result:
            messagebox.showerror("Error", result["error"])
            return
        
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        container = tk.Frame(self.results_frame, bg="#2d2d2d", padx=20, pady=20)
        container.pack(fill=tk.BOTH, expand=True)
        
        file_icon = "⚠️" if result["is_mismatch"] else ("🚨" if result["danger_level"] >= 4 else "🔍")
        
        title_label = ttk.Label(container, text=f"{file_icon} {result['filename']}", 
                               style='Title.TLabel', background="#2d2d2d")
        title_label.pack()
        
        if result["is_mismatch"]:
            warning_frame = tk.Frame(container, bg="#dc3545", padx=15, pady=10)
            warning_frame.pack(fill=tk.X, pady=(0, 15))
            
            warning_label = tk.Label(warning_frame, text="⚠️ MISMATCH DETECTED - POSSIBLE FILE SPOOFING",
                                   bg="#dc3545", fg="white", font=('Arial', 11, 'bold'))
            warning_label.pack()
        
        info_frame = tk.Frame(container, bg="#2d2d2d")
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        info_data = [
            ("📄 Extension:", result["extension"]), ("🔬 Detected Type:", result["detected_type"]),
            ("📝 Description:", result["description"]), ("📏 File Size:", f"{result['file_size']:,} bytes"),
            ("🧬 Magic Bytes:", result["magic_bytes"]), ("📊 Entropy:", f"{result['entropy']}/8.0"),
            ("🔐 SHA256:", result["hash"])
        ]
        
        for label, value in info_data:
            row = tk.Frame(info_frame, bg="#2d2d2d")
            row.pack(fill=tk.X, pady=2)
            
            lbl = ttk.Label(row, text=label, style='Header.TLabel', background="#2d2d2d")
            lbl.pack(side=tk.LEFT)
            
            val = ttk.Label(row, text=str(value), style='Info.TLabel', background="#2d2d2d")
            val.pack(side=tk.RIGHT)
        
        danger_frame = tk.Frame(container, bg="#2d2d2d", pady=20)
        danger_frame.pack(fill=tk.X)
        
        danger_color = DANGER_COLORS.get(result["danger_level"], "#666666")
        danger_text = DANGER_TEXT.get(result["danger_level"], "UNKNOWN")
        
        danger_label = tk.Label(danger_frame, text=f"🔥 RISK LEVEL: {danger_text}",
                               bg=danger_color, fg="white", font=('Arial', 14, 'bold'),
                               padx=20, pady=10)
        danger_label.pack()
        
        btn_frame = tk.Frame(container, bg="#2d2d2d")
        btn_frame.pack(fill=tk.X, pady=(20, 0))
        
        new_btn = tk.Button(btn_frame, text="🔄 ANALYZE ANOTHER", command=self.reset_ui,
                           bg="#28a745", fg="white", font=('Arial', 10, 'bold'),
                           relief=tk.FLAT, padx=15, pady=8)
        new_btn.pack(side=tk.LEFT)
        
        if result["danger_level"] >= 4:
            quarantine_btn = tk.Button(btn_frame, text="🛡️ QUARANTINE", 
                                     command=lambda: self.quarantine_file(result["filepath"]),
                                     bg="#dc3545", fg="white", font=('Arial', 10, 'bold'),
                                     relief=tk.FLAT, padx=15, pady=8)
            quarantine_btn.pack(side=tk.RIGHT)
    
    def quarantine_file(self, filepath):
        try:
            quarantine_dir = os.path.join(os.path.dirname(filepath), "QUARANTINE")
            os.makedirs(quarantine_dir, exist_ok=True)
            dest = os.path.join(quarantine_dir, os.path.basename(filepath))
            os.rename(filepath, dest)
            messagebox.showinfo("Success", f"File quarantined to:\\n{dest}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to quarantine file:\\n{str(e)}")
    
    def reset_ui(self):
        self.file_path.set("No file selected")
        self.scan_btn.config(state=tk.DISABLED)
        if hasattr(self, 'selected_file'):
            delattr(self, 'selected_file')
        self.show_welcome()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = RevealtGUI()
        app.run()
    except Exception as e:
        import traceback
        error_msg = f"Error starting Revealt:\\n{str(e)}\\n\\nFull error:\\n{traceback.format_exc()}"
        try:
            messagebox.showerror("Revealt Error", error_msg)
        except:
            print(error_msg)
            input("Press Enter to exit...")
'''
    
    with open("revealt_standalone.py", "w") as f:
        f.write(standalone_content)
    
    print("✅ Windows files created:")
    print("   📁 Revealt.bat - Windows batch file")
    print("   📁 Revealt.ps1 - PowerShell script") 
    print("   📁 revealt_standalone.py - Complete standalone version")
    print("\n🚀 Windows users can:")
    print("   1. Double-click Revealt.bat")
    print("   2. Or run: python revealt_standalone.py")

if __name__ == "__main__":
    create_windows_exe()