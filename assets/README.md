# Assets Directory

This directory contains application assets including images and icons.

## Structure

```
assets/
├── images/         # UI images and graphics
└── icons/          # Application icons
```

## Icons

### Application Icon

**Required Files:**
- `app_icon.ico` - Windows application icon (256x256, .ico format)
- `app_icon.png` - PNG version for other uses (512x512)

**How to Create:**
1. Design a 512x512 icon featuring a dog/cat or paw print
2. Use colors matching Windows 11 theme (#0078D4 blue recommended)
3. Export as PNG at 512x512
4. Convert to .ico using online tools or GIMP:
   - Include sizes: 16x16, 32x32, 48x48, 64x64, 128x128, 256x256
   - Save as `app_icon.ico`

**Free Icon Tools:**
- [RealFaviconGenerator](https://realfavicongenerator.net/)
- [ConvertICO](https://convertico.com/)
- [GIMP](https://www.gimp.org/) (free image editor)

## Images

### UI Images

**Optional images for enhanced UI:**
- `placeholder_dog.png` - Dog placeholder image
- `placeholder_cat.png` - Cat placeholder image
- `background.png` - Background image for welcome screen
- `logo.png` - Application logo (transparent background)

**Specifications:**
- Format: PNG with transparency
- Size: Various (will be resized as needed)
- Style: Modern, flat design preferred
- Colors: Match app theme

## Finding Free Assets

### Free Icon Sources:
- [Flaticon](https://www.flaticon.com/) - Free icons (with attribution)
- [Font Awesome](https://fontawesome.com/) - Icon library
- [Material Icons](https://fonts.google.com/icons) - Google's icon set
- [Icons8](https://icons8.com/) - Free icons

### Free Image Sources:
- [Unsplash](https://unsplash.com/) - Free high-quality photos
- [Pexels](https://www.pexels.com/) - Free stock photos
- [Pixabay](https://pixabay.com/) - Free images

## Current Status

Currently, the application uses Flet's built-in icons (Material Design).

Custom icons are **optional** but recommended for:
- Professional appearance
- Brand identity
- Windows taskbar icon
- Installer icon

## Adding Icons

1. Create or download icon files
2. Place in appropriate subdirectory
3. Update references in code if needed:
   - `build_windows.py` - Update icon path for .exe
   - `src/ui/app.py` - Update UI icons if using custom images

## Icon Design Guidelines

For best results with Windows 11:

✅ **Do:**
- Use simple, recognizable shapes
- Follow Fluent Design principles
- Use appropriate padding (10-15% margin)
- Include transparency
- Optimize file size

❌ **Don't:**
- Use too many details (won't scale well)
- Use complex gradients
- Forget transparency
- Use text in small icons
- Make it too complex

## Example Icon Concept

```
┌─────────────────┐
│                 │
│   🐕  +  🐈     │  Simple dog + cat silhouettes
│                 │  Blue accent color (#0078D4)
│   AI BRAIN 🧠   │  Optional: AI element
│                 │
└─────────────────┘
```

## License

Ensure any assets you add have appropriate licenses for commercial use.

Recommended licenses:
- CC0 (Public Domain)
- MIT
- Creative Commons Attribution (requires credit)

**Always check and comply with license terms!**
