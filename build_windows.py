"""
Windows Build Script
Creates a standalone .exe for Windows 11
"""
import os
import sys
import shutil
import subprocess
from pathlib import Path

import config


def clean_build_dirs():
    """Clean build directories"""
    print("Cleaning build directories...")
    dirs_to_clean = ['build', 'dist', '__pycache__']

    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  Removed {dir_name}/")

    # Clean .spec files
    for spec_file in Path('.').glob('*.spec'):
        spec_file.unlink()
        print(f"  Removed {spec_file}")


def create_pyinstaller_spec():
    """Create PyInstaller spec file"""
    spec_content = f"""# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('assets', 'assets'),
        ('config.py', '.'),
        ('src', 'src'),
    ],
    hiddenimports=[
        'flet',
        'tensorflow',
        'PIL',
        'numpy',
        'cv2',
    ],
    hookspath=[],
    hooksconfig={{}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='{config.APP_NAME.replace(" ", "")}',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/icons/app_icon.ico' if os.path.exists('assets/icons/app_icon.ico') else None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='{config.APP_NAME.replace(" ", "")}',
)
"""

    spec_file = "app.spec"
    with open(spec_file, 'w') as f:
        f.write(spec_content)

    print(f"Created {spec_file}")
    return spec_file


def build_executable(spec_file):
    """Build executable using PyInstaller"""
    print("\nBuilding Windows executable...")
    print("This may take several minutes...\n")

    cmd = [
        sys.executable,
        '-m',
        'PyInstaller',
        spec_file,
        '--clean',
        '--noconfirm',
    ]

    try:
        subprocess.run(cmd, check=True)
        print("\n✓ Build completed successfully!")
        print(f"\nExecutable location: dist/{config.APP_NAME.replace(' ', '')}/")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Build failed: {e}")
        return False


def create_installer_info():
    """Create installer information file"""
    info_content = f"""# {config.APP_NAME} - Windows Distribution

## Installation

1. Extract all files from the archive
2. Run `{config.APP_NAME.replace(" ", "")}.exe`
3. The application will start automatically

## System Requirements

- Windows 11 (recommended) or Windows 10
- 4GB RAM minimum, 8GB recommended
- 500MB free disk space
- Internet connection for initial model download

## First Run

On first run, the application will:
1. Load the AI classification model (may take 30-60 seconds)
2. Create necessary cache directories
3. Be ready to classify animal breeds

## Usage

1. Click "Select Image" to choose a photo
2. Wait for the AI to analyze the image
3. View the classification results with confidence scores
4. Upload more images to classify

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- WebP (.webp)

## Support

For issues or questions, please visit the project repository.

## Version

{config.APP_VERSION}

---
Built with ❤️ using Python, TensorFlow, and Flet
"""

    dist_dir = f"dist/{config.APP_NAME.replace(' ', '')}"
    if os.path.exists(dist_dir):
        info_file = os.path.join(dist_dir, "README.txt")
        with open(info_file, 'w') as f:
            f.write(info_content)
        print(f"Created {info_file}")


def main():
    """Main build process"""
    print("="*60)
    print(f" Building {config.APP_NAME} for Windows 11")
    print(f" Version: {config.APP_VERSION}")
    print("="*60)
    print()

    # Check PyInstaller
    try:
        import PyInstaller
    except ImportError:
        print("✗ PyInstaller not found. Installing...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'pyinstaller'], check=True)

    # Clean old builds
    clean_build_dirs()

    # Create spec file
    spec_file = create_pyinstaller_spec()

    # Build executable
    success = build_executable(spec_file)

    if success:
        # Create additional info
        create_installer_info()

        print("\n" + "="*60)
        print(" Build Summary")
        print("="*60)
        print(f"\n✓ Executable created successfully!")
        print(f"\nLocation: dist/{config.APP_NAME.replace(' ', '')}/")
        print(f"\nTo distribute:")
        print(f"  1. Zip the entire dist/{config.APP_NAME.replace(' ', '')}/ folder")
        print(f"  2. Share with users")
        print(f"  3. Users extract and run the .exe file")
        print("\n" + "="*60)
    else:
        print("\n✗ Build failed. Please check error messages above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
