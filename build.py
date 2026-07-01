#!/usr/bin/env python3
"""
Build script for Lensnap – creates a standalone executable.
Run: python build.py
"""

import os
import sys
import shutil
import subprocess

def clean_build():
    """Remove previous build artifacts."""
    for folder in ["build", "dist", "__pycache__"]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"Removed {folder}")
    for root, dirs, files in os.walk("."):
        for d in dirs:
            if d == "__pycache__":
                shutil.rmtree(os.path.join(root, d))

def build():
    """Run PyInstaller with the correct options."""
    print("Building Lensnap...")

    # The command:
    # --onefile       : single .exe
    # --windowed      : no console window
    # --name "Lensnap": output name
    # --add-data      : include the resources folder
    # --clean         : clean PyInstaller cache
    # --log-level INFO: see progress
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name", "Lensnap",
        "--add-data", "resources;resources",
        "--clean",
        "--log-level", "INFO",
        "main.py"
    ]

    # Run PyInstaller
    subprocess.check_call(cmd)

    print("\n✅ Build complete!")
    print(f"Executable created at: {os.path.abspath('dist/Lensnap.exe')}")

if __name__ == "__main__":
    clean_build()
    build()