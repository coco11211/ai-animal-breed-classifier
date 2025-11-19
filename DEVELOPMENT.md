# Development Guide

Complete guide for developers working on AI Animal Breed Classifier.

## Table of Contents

- [Setup](#setup)
- [Project Structure](#project-structure)
- [Architecture](#architecture)
- [Development Workflow](#development-workflow)
- [Testing](#testing)
- [Building](#building)
- [Debugging](#debugging)
- [Best Practices](#best-practices)

## Setup

### Prerequisites

- **Python**: 3.11 or higher
- **Git**: Latest version
- **Windows**: 10/11 (64-bit) for Windows builds
- **RAM**: 8GB minimum
- **Storage**: 2GB free space

### Initial Setup

```bash
# Clone repository
git clone https://github.com/yourusername/ai-animal-breed-classifier.git
cd ai-animal-breed-classifier

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import tensorflow; print(tensorflow.__version__)"
python -c "import flet; print(flet.__version__)"
```

### IDE Setup

#### VS Code (Recommended)

1. Install Python extension
2. Install Pylance for better IntelliSense
3. Create `.vscode/settings.json`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "python.analysis.typeCheckingMode": "basic"
}
```

#### PyCharm

1. Open project
2. Configure Python interpreter to use `venv`
3. Enable PEP 8 inspections
4. Configure run configurations for `main.py`

## Project Structure

```
ai-animal-breed-classifier/
├── main.py                 # Entry point
├── config.py              # Configuration
├── build_windows.py       # Build script
├── test_classifier.py     # Test script
│
├── src/                   # Source code
│   ├── models/           # AI models
│   │   ├── __init__.py
│   │   └── breed_classifier.py
│   ├── ui/               # User interface
│   │   ├── __init__.py
│   │   └── app.py
│   └── utils/            # Utilities
│       ├── __init__.py
│       └── image_processor.py
│
├── assets/               # Assets
│   ├── images/          # UI images
│   └── icons/           # App icons
│
├── data/                # Data files
│   ├── cache/          # Model cache
│   ├── temp/           # Temporary files
│   └── sample_images/  # Test images
│
└── docs/               # Documentation
```

## Architecture

### Components

#### 1. Model Layer (`src/models/`)

**BreedClassifier**
- Handles AI model operations
- Uses MobileNetV2 with transfer learning
- Manages predictions and confidence scores

Key methods:
```python
classifier.load_model()              # Load/build model
classifier.predict(img_path)         # Get predictions
classifier.predict_detailed(img)     # Get detailed results
```

#### 2. UI Layer (`src/ui/`)

**AnimalBreedClassifierApp**
- Built with Flet framework
- Modern Windows 11 design
- Handles user interactions

Key features:
- Image upload via file picker
- Real-time classification
- Results visualization
- Theme switching

#### 3. Utilities (`src/utils/`)

**ImageProcessor**
- Image validation
- Format conversion
- Preprocessing
- Display preparation

### Data Flow

```
User → UI (Flet) → Image Processor → Classifier → Results → UI Display
```

1. User selects image
2. UI validates and displays image
3. ImageProcessor prepares image
4. Classifier predicts breed
5. Results displayed in UI

## Development Workflow

### Running the App

```bash
# Standard run
python main.py

# With debugging
python -m pdb main.py
```

### Making Changes

#### 1. Create Feature Branch

```bash
git checkout -b feature/your-feature-name
```

#### 2. Make Changes

Edit relevant files:
- UI changes → `src/ui/app.py`
- Model changes → `src/models/breed_classifier.py`
- Config changes → `config.py`

#### 3. Test Changes

```bash
# Run app
python main.py

# Run tests
python test_classifier.py
```

#### 4. Commit Changes

```bash
git add .
git commit -m "Add feature: description"
git push origin feature/your-feature-name
```

### Code Style

Follow PEP 8:

```bash
# Install formatters
pip install black pylint flake8

# Format code
black src/

# Lint code
pylint src/

# Check style
flake8 src/
```

## Testing

### Manual Testing

```bash
# Test with specific image
python test_classifier.py path/to/image.jpg

# Interactive testing
python test_classifier.py
```

### Testing Checklist

- [ ] UI loads correctly
- [ ] Image upload works
- [ ] Classification produces results
- [ ] Confidence scores display
- [ ] Theme switching works
- [ ] Error handling works
- [ ] Different image formats work
- [ ] Multiple classifications work

### Performance Testing

```python
import time

start = time.time()
results = classifier.predict(image_path)
duration = time.time() - start

print(f"Inference time: {duration:.2f}s")
```

## Building

### Development Build

```bash
# Quick build (faster, larger)
pyinstaller main.py --onedir --windowed
```

### Production Build

```bash
# Full production build
python build_windows.py
```

Build output: `dist/AIAnimalBreedClassifier/`

### Build Troubleshooting

**Import errors in .exe:**
```python
# Add to .spec file hidden imports
hiddenimports=['missing_module']
```

**Large file size:**
- Exclude unnecessary packages
- Use UPX compression
- Consider one-file build

**Icon not showing:**
- Verify icon path in build_windows.py
- Ensure icon is .ico format
- Check icon includes all sizes

## Debugging

### Debug Mode

Add to `config.py`:
```python
DEBUG = True
VERBOSE_LOGGING = True
```

### Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
logger.info("Info message")
logger.error("Error message")
```

### Common Issues

**TensorFlow warnings:**
```python
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
```

**Flet hot reload:**
```python
# Run with hot reload
flet run main.py --web
```

**Memory issues:**
```python
# Clear TensorFlow session
from tensorflow.keras import backend as K
K.clear_session()
```

## Best Practices

### Code Organization

✅ **Do:**
- Keep functions focused (single responsibility)
- Use type hints
- Write docstrings
- Handle exceptions properly
- Use constants from config.py

❌ **Don't:**
- Hardcode values
- Mix UI and business logic
- Ignore errors silently
- Use global variables unnecessarily

### Performance

**Optimize:**
- Load model once (singleton pattern)
- Use threading for long operations
- Cache processed images
- Resize large images

**Avoid:**
- Blocking UI thread
- Loading model repeatedly
- Processing huge images
- Memory leaks

### Security

**Validate:**
- Image file paths
- File sizes
- File formats
- User inputs

**Sanitize:**
- File names
- Error messages
- User-provided paths

## Git Workflow

### Branches

- `main` - Production-ready code
- `develop` - Development branch
- `feature/*` - New features
- `bugfix/*` - Bug fixes
- `hotfix/*` - Critical fixes

### Commit Messages

```
feat: Add webcam support
fix: Correct confidence calculation
docs: Update README
style: Format code with black
refactor: Simplify image processing
test: Add unit tests for classifier
```

### Pull Requests

1. Create descriptive PR title
2. Describe changes
3. Link related issues
4. Request review
5. Address feedback
6. Merge when approved

## Resources

### Documentation

- [TensorFlow Docs](https://www.tensorflow.org/api_docs)
- [Flet Docs](https://flet.dev/docs/)
- [Python Docs](https://docs.python.org/3/)

### Tools

- [Python](https://www.python.org/)
- [VS Code](https://code.visualstudio.com/)
- [Git](https://git-scm.com/)
- [PyInstaller](https://pyinstaller.org/)

### Community

- GitHub Issues
- GitHub Discussions
- Stack Overflow
- Python Discord

## Getting Help

1. Check documentation
2. Search existing issues
3. Ask in discussions
4. Create new issue
5. Contact maintainers

---

Happy coding! 🚀
