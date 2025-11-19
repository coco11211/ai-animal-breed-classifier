"""
Image processing utilities for the application
"""
import os
import io
import base64
from PIL import Image, ImageOps, ImageEnhance
import numpy as np
import config


class ImageProcessor:
    """Handles image processing operations"""

    @staticmethod
    def validate_image(file_path):
        """
        Validate if file is a valid image

        Args:
            file_path: Path to image file

        Returns:
            Tuple (is_valid, error_message)
        """
        # Check if file exists
        if not os.path.exists(file_path):
            return False, "File does not exist"

        # Check file size
        file_size = os.path.getsize(file_path)
        if file_size > config.MAX_IMAGE_SIZE:
            return False, f"File too large. Maximum size is {config.MAX_IMAGE_SIZE / (1024*1024):.1f}MB"

        if file_size == 0:
            return False, "File is empty"

        # Check file extension
        _, ext = os.path.splitext(file_path)
        if ext.lower() not in config.SUPPORTED_FORMATS:
            return False, f"Unsupported format. Supported formats: {', '.join(config.SUPPORTED_FORMATS)}"

        # Try to open image
        try:
            with Image.open(file_path) as img:
                img.verify()
            return True, ""
        except Exception as e:
            return False, f"Invalid image file: {str(e)}"

    @staticmethod
    def load_image(file_path):
        """
        Load and return PIL Image

        Args:
            file_path: Path to image file

        Returns:
            PIL Image object or None
        """
        is_valid, error = ImageProcessor.validate_image(file_path)
        if not is_valid:
            raise ValueError(error)

        img = Image.open(file_path)
        return img

    @staticmethod
    def resize_image(img, max_size=(800, 800), maintain_aspect=True):
        """
        Resize image while maintaining aspect ratio

        Args:
            img: PIL Image
            max_size: Maximum dimensions (width, height)
            maintain_aspect: Whether to maintain aspect ratio

        Returns:
            Resized PIL Image
        """
        if maintain_aspect:
            img.thumbnail(max_size, Image.Resampling.LANCZOS)
        else:
            img = img.resize(max_size, Image.Resampling.LANCZOS)
        return img

    @staticmethod
    def auto_orient(img):
        """
        Auto-orient image based on EXIF data

        Args:
            img: PIL Image

        Returns:
            Oriented PIL Image
        """
        return ImageOps.exif_transpose(img)

    @staticmethod
    def enhance_image(img, brightness=1.0, contrast=1.0, sharpness=1.0):
        """
        Enhance image quality

        Args:
            img: PIL Image
            brightness: Brightness factor (1.0 = no change)
            contrast: Contrast factor (1.0 = no change)
            sharpness: Sharpness factor (1.0 = no change)

        Returns:
            Enhanced PIL Image
        """
        if brightness != 1.0:
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(brightness)

        if contrast != 1.0:
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(contrast)

        if sharpness != 1.0:
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(sharpness)

        return img

    @staticmethod
    def convert_to_rgb(img):
        """
        Convert image to RGB mode

        Args:
            img: PIL Image

        Returns:
            RGB PIL Image
        """
        if img.mode != 'RGB':
            img = img.convert('RGB')
        return img

    @staticmethod
    def save_image(img, output_path, quality=95):
        """
        Save image to file

        Args:
            img: PIL Image
            output_path: Output file path
            quality: JPEG quality (1-100)
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        img.save(output_path, quality=quality, optimize=True)

    @staticmethod
    def image_to_base64(img):
        """
        Convert PIL Image to base64 string

        Args:
            img: PIL Image

        Returns:
            Base64 encoded string
        """
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        return img_str

    @staticmethod
    def base64_to_image(base64_str):
        """
        Convert base64 string to PIL Image

        Args:
            base64_str: Base64 encoded string

        Returns:
            PIL Image
        """
        img_data = base64.b64decode(base64_str)
        img = Image.open(io.BytesIO(img_data))
        return img

    @staticmethod
    def get_image_info(img):
        """
        Get image information

        Args:
            img: PIL Image

        Returns:
            Dictionary with image info
        """
        return {
            'width': img.width,
            'height': img.height,
            'mode': img.mode,
            'format': img.format,
            'size_bytes': len(img.tobytes())
        }

    @staticmethod
    def prepare_for_display(file_path, max_display_size=(600, 600)):
        """
        Prepare image for display in UI

        Args:
            file_path: Path to image file
            max_display_size: Maximum display dimensions

        Returns:
            PIL Image ready for display
        """
        img = ImageProcessor.load_image(file_path)
        img = ImageProcessor.auto_orient(img)
        img = ImageProcessor.convert_to_rgb(img)
        img = ImageProcessor.resize_image(img, max_display_size, maintain_aspect=True)
        return img

    @staticmethod
    def prepare_for_classification(file_path):
        """
        Prepare image for AI classification

        Args:
            file_path: Path to image file

        Returns:
            PIL Image ready for classification
        """
        img = ImageProcessor.load_image(file_path)
        img = ImageProcessor.auto_orient(img)
        img = ImageProcessor.convert_to_rgb(img)
        return img
