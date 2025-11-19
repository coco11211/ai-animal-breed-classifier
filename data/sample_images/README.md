# Sample Images

This directory contains sample images for testing the classifier.

## Purpose

Sample images are used for:
- Testing the application
- Demonstrating functionality
- Validating model accuracy
- Development and debugging

## Adding Sample Images

### Where to Find Free Animal Images

**Free Stock Photo Sites:**
- [Unsplash](https://unsplash.com/s/photos/dog-breed) - High-quality dog/cat photos
- [Pexels](https://www.pexels.com/search/dog/) - Free stock photos
- [Pixabay](https://pixabay.com/images/search/cat/) - Free images
- [Wikimedia Commons](https://commons.wikimedia.org/) - Public domain images

### Recommended Test Images

**Dogs (Good Coverage):**
1. Labrador Retriever - Most common breed
2. German Shepherd - Popular working dog
3. Golden Retriever - Family dog
4. French Bulldog - Small breed
5. Poodle - Curly coat variety
6. Beagle - Hound group
7. Husky - Distinctive markings
8. Chihuahua - Tiny breed

**Cats (Good Coverage):**
1. Persian - Long hair
2. Siamese - Distinctive coloring
3. Maine Coon - Large breed
4. British Shorthair - Round face
5. Bengal - Spotted coat
6. Sphynx - Hairless
7. Ragdoll - Blue eyes
8. Scottish Fold - Folded ears

### Image Guidelines

✅ **Good Test Images:**
- Clear, well-lit photos
- Single animal in frame
- Front or side view
- High resolution (at least 500x500)
- Minimal background distractions
- Natural poses

❌ **Avoid:**
- Blurry or dark images
- Multiple animals
- Heavy filters or editing
- Extreme angles
- Too much background
- Very small images

### File Format

Supported formats:
- `.jpg` / `.jpeg` (recommended)
- `.png`
- `.bmp`
- `.webp`

### File Naming

Use descriptive names:
```
labrador_1.jpg
german_shepherd_puppy.jpg
persian_cat.jpg
siamese_side_view.png
```

## Usage

### For Testing

Run the test script with sample images:

```bash
# Test specific image
python test_classifier.py data/sample_images/labrador_1.jpg

# Test all images
python test_classifier.py
```

### For Development

Access sample images in code:

```python
from pathlib import Path

sample_dir = Path("data/sample_images")
sample_images = list(sample_dir.glob("*.jpg"))

for img_path in sample_images:
    # Process image
    results = classifier.predict(str(img_path))
```

## Current Status

**No sample images included by default** to keep repository size small.

Users should:
1. Download their own test images
2. Place them in this directory
3. Run tests

## License Considerations

If you commit sample images to the repository:

⚠️ **Important:**
- Only use images you own or have rights to
- Check license terms (prefer CC0, public domain)
- Add attribution if required
- Don't commit copyrighted images without permission

### Safe Options:
1. Your own photos
2. Public domain images
3. CC0 (Creative Commons Zero) images
4. Images with explicit permission

## Creating Your Own Dataset

For best results, create your own test dataset:

1. **Take Photos:**
   - Visit local animal shelters
   - Attend dog shows
   - Use your own pets
   - Ask friends for photos

2. **Organize:**
   ```
   sample_images/
   ├── dogs/
   │   ├── labrador/
   │   ├── shepherd/
   │   └── ...
   └── cats/
       ├── persian/
       ├── siamese/
       └── ...
   ```

3. **Validate:**
   - Test each image
   - Verify correct breed labels
   - Check for quality issues

## Example Test Results

After adding sample images, you should see:

```
Testing: labrador_1.jpg
----------------------------------------
  ✓ Labrador Retriever (92.3%)

Testing: siamese_cat.jpg
----------------------------------------
  ✓ Siamese (88.7%)
```

## Contributing

If you have high-quality, properly licensed sample images:

1. Ensure proper licensing (CC0 preferred)
2. Name descriptively
3. Submit via pull request
4. Include license info in commit message

---

Happy testing! 🐕🐈
