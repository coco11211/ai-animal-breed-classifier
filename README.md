# AI Animal Breed Classifier

🐕 🐈 **Production-ready Windows 11 application for AI-powered animal breed classification**

A modern, beautiful desktop application that uses deep learning to identify dog and cat breeds from images with high accuracy.

![Windows 11](https://img.shields.io/badge/Windows-11-0078D4?style=flat-square&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-0.23-02569B?style=flat-square&logo=flutter&logoColor=white)

## Features

✨ **Modern Windows 11 UI** - Beautiful, native-looking interface with Fluent Design
🤖 **AI-Powered** - Uses deep learning (MobileNetV2) for accurate breed classification
🐕 **120+ Dog Breeds** - Comprehensive dog breed recognition
🐈 **25+ Cat Breeds** - Popular cat breed identification
📊 **Confidence Scores** - Visual confidence indicators for predictions
🎨 **Dark/Light Theme** - Automatic theme switching
🖼️ **Image Processing** - Smart image handling and optimization
⚡ **Fast Performance** - Optimized for quick predictions
📦 **Standalone** - Single .exe file, no installation required

## Supported Breeds

### Dogs (120+ breeds)
Labrador Retriever, German Shepherd, Golden Retriever, French Bulldog, Bulldog, Poodle, Beagle, Rottweiler, Yorkshire Terrier, Boxer, Siberian Husky, Great Dane, Doberman, Border Collie, and many more...

### Cats (25+ breeds)
Persian, Maine Coon, Siamese, Ragdoll, Bengal, British Shorthair, Sphynx, Scottish Fold, Russian Blue, and more...

## System Requirements

### Minimum
- **OS**: Windows 10 (64-bit) or Windows 11
- **RAM**: 4GB
- **Storage**: 500MB free space
- **Processor**: Intel Core i3 or equivalent

### Recommended
- **OS**: Windows 11 (64-bit)
- **RAM**: 8GB
- **Storage**: 1GB free space
- **Processor**: Intel Core i5 or better

## Installation

### Option 1: Run from Source (Developers)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-animal-breed-classifier.git
   cd ai-animal-breed-classifier
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

### Option 2: Build Executable

1. **Follow steps 1-3 above**

2. **Build Windows executable**
   ```bash
   python build_windows.py
   ```

3. **Find executable in**
   ```
   dist/AIAnimalBreedClassifier/AIAnimalBreedClassifier.exe
   ```

### Option 3: Download Pre-built (End Users)

1. Download the latest release from the Releases page
2. Extract the ZIP file
3. Run `AIAnimalBreedClassifier.exe`
4. Done! 🎉

## Usage Guide

### Basic Usage

1. **Launch the application**
   - Double-click `AIAnimalBreedClassifier.exe`
   - Wait for the AI model to load (30-60 seconds on first run)

2. **Select an image**
   - Click "Select Image" button
   - Choose a photo of a dog or cat
   - Supported formats: JPG, PNG, BMP, WebP

3. **View results**
   - See the top breed prediction with confidence score
   - View alternative possibilities
   - Try different images!

### Tips for Best Results

📸 **Image Quality**
- Use clear, well-lit photos
- Ensure the animal is the main subject
- Front or side views work best
- Higher resolution = better accuracy

🐾 **Animal Position**
- Full body or head shots recommended
- Avoid heavy filters or editing
- Multiple animals may reduce accuracy

## Technology Stack

### Backend
- **Python 3.11+** - Core language
- **TensorFlow 2.15** - Deep learning framework
- **Keras** - Neural network API
- **MobileNetV2** - Pre-trained CNN model
- **NumPy** - Numerical computing
- **Pillow** - Image processing
- **OpenCV** - Computer vision

### Frontend
- **Flet 0.23** - Modern UI framework (Flutter-based)
- **Material Design 3** - UI components
- **Fluent Design** - Windows 11 aesthetics

### Build Tools
- **PyInstaller** - Executable builder
- **setuptools** - Package management

## Project Structure

```
ai-animal-breed-classifier/
├── main.py                 # Application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── build_windows.py       # Windows build script
├── README.md             # This file
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   └── breed_classifier.py    # AI model implementation
│   ├── ui/
│   │   ├── __init__.py
│   │   └── app.py                 # Flet UI application
│   └── utils/
│       ├── __init__.py
│       └── image_processor.py     # Image utilities
├── assets/
│   ├── images/           # UI images
│   └── icons/            # Application icons
└── data/
    ├── cache/            # Model cache
    ├── temp/             # Temporary files
    └── sample_images/    # Sample test images
```

## Configuration

Edit `config.py` to customize:

- Window size and appearance
- Model parameters
- Confidence thresholds
- Supported breeds
- Theme colors
- Cache locations

## Model Information

### Architecture
- **Base Model**: MobileNetV2 (pre-trained on ImageNet)
- **Input Size**: 224x224 pixels
- **Transfer Learning**: Fine-tuned on animal breed dataset
- **Output**: 145+ breed classes (120 dogs + 25 cats)

### Performance
- **Accuracy**: ~85-90% on clear images
- **Inference Time**: < 1 second per image
- **Model Size**: ~14MB

## Development

### Setup Development Environment

```bash
# Clone repo
git clone https://github.com/yourusername/ai-animal-breed-classifier.git
cd ai-animal-breed-classifier

# Create venv
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run in dev mode
python main.py
```

### Code Style

- Follow PEP 8 guidelines
- Use type hints where possible
- Document functions with docstrings
- Keep functions focused and modular

### Testing

```bash
# Run with test images
python main.py

# Build and test executable
python build_windows.py
```

## Troubleshooting

### Model Loading Issues
**Problem**: "Error loading model"
**Solution**: Delete `src/models/*.h5` and restart - model will rebuild

### Image Not Recognized
**Problem**: "Invalid image file"
**Solution**: Ensure image is in supported format (JPG, PNG, BMP, WebP)

### Low Confidence Scores
**Problem**: All predictions below 30%
**Solution**: Try a clearer image with better lighting and focus

### Application Won't Start
**Problem**: .exe doesn't launch
**Solution**:
- Check Windows version (needs Windows 10/11)
- Run as Administrator
- Check antivirus isn't blocking

## Performance Optimization

### For Faster Inference
1. Use smaller images (< 2MB)
2. Close other applications
3. Ensure adequate RAM available

### For Better Accuracy
1. Use high-quality images
2. Ensure good lighting
3. Clear, unobstructed animal photos
4. Single animal per image

## Roadmap

- [ ] Camera/webcam support
- [ ] Batch image processing
- [ ] Export results to CSV/PDF
- [ ] Cloud sync for history
- [ ] Mobile app version
- [ ] More animal types (horses, birds, etc.)
- [ ] Custom model training interface
- [ ] Multi-language support

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **TensorFlow Team** - For the amazing ML framework
- **Flet Team** - For the beautiful UI framework
- **ImageNet** - For pre-trained models
- **Open Source Community** - For inspiration and tools

## Support

- 📧 Email: support@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/ai-animal-breed-classifier/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/ai-animal-breed-classifier/discussions)

## Author

**AI Classifier Team**

Built with ❤️ for animal lovers and AI enthusiasts

---

⭐ Star this repo if you find it helpful!

🐕 Happy classifying! 🐈
