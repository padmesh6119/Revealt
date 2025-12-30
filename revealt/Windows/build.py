#!/usr/bin/env python3
"""
Build script for Revealt GUI - Creates Windows executable
"""

import os
import sys
import subprocess
import shutil

def install_pyinstaller():
    """Install PyInstaller if not available"""
    try:
        import PyInstaller
        print("✅ PyInstaller already installed")
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

def build_exe():
    """Build Windows executable"""
    print("🔨 Building Revealt.exe...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable
        "--windowed",                   # No console window
        "--name=Revealt",              # Output name
        "--icon=NONE",                 # No icon for now
        "--add-data=revealt_gui.py;.",  # Include source
        "revealt_gui.py"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("✅ Build successful!")
        
        # Move exe to Windows folder
        if os.path.exists("dist/Revealt.exe"):
            if os.path.exists("Revealt.exe"):
                os.remove("Revealt.exe")
            shutil.move("dist/Revealt.exe", "Revealt.exe")
            print("📁 Revealt.exe created successfully!")
            
            # Cleanup
            if os.path.exists("build"):
                shutil.rmtree("build")
            if os.path.exists("dist"):
                shutil.rmtree("dist")
            if os.path.exists("Revealt.spec"):
                os.remove("Revealt.spec")
            
            print("\n🎉 REVEALT.EXE IS READY!")
            print("   Double-click Revealt.exe to run the GUI")
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    
    return True

def main():
    print("🧠 Revealt GUI Builder")
    print("=" * 30)
    
    # Check if we're in the right directory
    if not os.path.exists("revealt_gui.py"):
        print("❌ Error: revealt_gui.py not found!")
        print("   Run this script from the Windows folder")
        return
    
    # Install PyInstaller
    install_pyinstaller()
    
    # Build executable
    if build_exe():
        print("\n🚀 Ready to deploy!")
        print("   Share Revealt.exe with anyone - no Python required!")
    else:
        print("\n💥 Build failed. Check the errors above.")

if __name__ == "__main__":
    main()