# Contributing to AI Animal Breed Classifier

Thank you for your interest in contributing! 🎉

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](https://github.com/yourusername/ai-animal-breed-classifier/issues)
2. If not, create a new issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots (if applicable)
   - System information (Windows version, Python version)

### Suggesting Features

1. Check [Discussions](https://github.com/yourusername/ai-animal-breed-classifier/discussions) for similar ideas
2. Create a new discussion with:
   - Feature description
   - Use case/motivation
   - Proposed implementation (optional)

### Code Contributions

#### Setup Development Environment

```bash
# Fork the repo on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ai-animal-breed-classifier.git
cd ai-animal-breed-classifier

# Add upstream remote
git remote add upstream https://github.com/original/ai-animal-breed-classifier.git

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

#### Making Changes

1. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow PEP 8 style guide
   - Add docstrings to functions
   - Update comments as needed
   - Keep commits focused and atomic

3. **Test your changes**
   ```bash
   python main.py  # Test the app
   python build_windows.py  # Test the build
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description of changes"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create Pull Request**
   - Go to GitHub and create a PR
   - Describe your changes
   - Link related issues

#### Code Style

- **PEP 8**: Follow Python style guide
- **Type Hints**: Use where possible
- **Docstrings**: Document all functions
- **Comments**: Explain complex logic
- **Naming**: Use descriptive variable names

#### Example

```python
def calculate_confidence_score(predictions: np.ndarray, threshold: float = 0.3) -> float:
    """
    Calculate the confidence score from model predictions.

    Args:
        predictions: NumPy array of prediction probabilities
        threshold: Minimum threshold for valid predictions

    Returns:
        float: Confidence score between 0.0 and 1.0
    """
    max_pred = np.max(predictions)
    return max_pred if max_pred >= threshold else 0.0
```

### Areas for Contribution

#### High Priority
- [ ] Add webcam/camera support
- [ ] Implement batch processing
- [ ] Add export functionality (PDF, CSV)
- [ ] Improve model accuracy
- [ ] Add unit tests

#### Medium Priority
- [ ] Multi-language support
- [ ] History/favorites feature
- [ ] Image editing tools
- [ ] Cloud sync
- [ ] Performance optimizations

#### Good First Issues
- [ ] UI improvements
- [ ] Documentation updates
- [ ] Bug fixes
- [ ] Adding more breeds
- [ ] Sample images

### Testing

Currently, the project uses manual testing:

1. **UI Testing**
   - Test all buttons and interactions
   - Test with various image formats
   - Test error handling

2. **Model Testing**
   - Test with different animal images
   - Verify confidence scores
   - Check edge cases

3. **Build Testing**
   - Build executable
   - Test on clean Windows installation
   - Verify all features work

**Future**: We plan to add automated tests using pytest.

### Documentation

Help improve documentation:

- Fix typos or unclear sections
- Add examples and screenshots
- Translate to other languages
- Create video tutorials
- Write blog posts

### Review Process

1. **Submission**: Create pull request
2. **Review**: Maintainers review code
3. **Feedback**: Address review comments
4. **Approval**: Get approval from maintainer
5. **Merge**: Changes merged to main branch

### Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Provide constructive feedback
- Focus on the issue, not the person
- Help others learn and grow

### Questions?

- 💬 Join [Discussions](https://github.com/yourusername/ai-animal-breed-classifier/discussions)
- 📧 Email: dev@example.com
- 🐛 Open an [Issue](https://github.com/yourusername/ai-animal-breed-classifier/issues)

## Thank You!

Every contribution, big or small, is valued and appreciated! 🙏

---

Happy coding! 💻
