"""
Utility functions for loading resources (styles, icons) from the filesystem.
Works both in development and when packaged with PyInstaller.
"""

import os
import sys


def resource_path(relative_path: str) -> str:
    """
    Get absolute path to resource, works for dev and for PyInstaller.
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


def load_stylesheet(filename: str = "dark_theme.qss") -> str:
    """Load Qt stylesheet from resources/styles/."""
    style_path = resource_path(os.path.join("resources", "styles", filename))
    try:
        with open(style_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Warning: Stylesheet not found at {style_path}")
        return ""