"""
AI Animal Breed Classifier - Main Entry Point
Production-ready Windows 11 application
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

import flet as ft
from src.ui.app import main as app_main
import config


def main():
    """Launch the application"""
    print(f"Starting {config.APP_NAME} v{config.APP_VERSION}")
    print("Loading application...")

    # Launch Flet app
    ft.app(
        target=app_main,
        name=config.APP_NAME,
        assets_dir="assets",
    )


if __name__ == "__main__":
    main()
