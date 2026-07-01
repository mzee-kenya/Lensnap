#!/usr/bin/env python3
"""
Lensnap - Camera & Video Desktop Application
Entry point for the application.
"""

import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

# Set the base directory for resources (works with PyInstaller)
if getattr(sys, 'frozen', False):
    # Running as a bundled executable
    os.chdir(os.path.dirname(sys.executable))

# Import the main window class
from src.main_window import MainWindow


def main():
    """
    Application entry point.
    - Enables high DPI scaling for sharp UI on 4K/retina displays.
    - Creates the QApplication instance.
    - Shows the main window.
    - Executes the event loop.
    """
    # Enable high DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("Lensnap")
    app.setOrganizationName("Lensnap")

    # Create and show the main window
    window = MainWindow()
    window.show()

    # Start the event loop and exit cleanly
    sys.exit(app.exec())


if __name__ == "__main__":
    main()