# Quick Start Guide

Get started with AI Animal Breed Classifier in 5 minutes!

## For End Users (Windows 11)

### Download & Run

1. **Download** the latest release
2. **Extract** the ZIP file to any folder
3. **Double-click** `AIAnimalBreedClassifier.exe`
4. **Wait** for model to load (first time takes ~60 seconds)
5. **Click** "Select Image"
6. **Choose** a photo of your dog or cat
7. **See** the results instantly!

### Tips

✅ **Best Results**
- Use clear, well-lit photos
- Single animal per image
- Front or side view
- JPEG or PNG format

❌ **Avoid**
- Blurry or dark photos
- Multiple animals
- Heavy filters
- Very small images

## For Developers

### Quick Setup

```bash
# Clone
git clone https://github.com/yourusername/ai-animal-breed-classifier.git
cd ai-animal-breed-classifier

# Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Run
python main.py
```

### Build Executable

```bash
python build_windows.py
```

Find your .exe in `dist/AIAnimalBreedClassifier/`

## Troubleshooting

**App won't start?**
- Right-click → Run as Administrator
- Check Windows Defender isn't blocking it

**Model loading slow?**
- First run always takes longer (downloads model)
- Subsequent runs are faster

**Low accuracy?**
- Try a different photo
- Ensure animal is clearly visible
- Check lighting and focus

## Next Steps

📖 Read the full [README.md](README.md) for detailed documentation
🔧 Check [config.py](config.py) for customization options
🐛 Report issues on GitHub

---

Happy classifying! 🐕🐈
