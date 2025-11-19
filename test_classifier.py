"""
Test script for the AI Animal Breed Classifier
This script helps test the classifier without running the full UI
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.models.breed_classifier import BreedClassifier
from src.utils.image_processor import ImageProcessor
import config


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f" {text}")
    print("="*60 + "\n")


def test_model_loading():
    """Test model loading"""
    print_header("Testing Model Loading")

    try:
        print("Creating classifier instance...")
        classifier = BreedClassifier()

        print("Building/loading model...")
        classifier.load_model()

        print("✓ Model loaded successfully!")
        print(f"  - Model loaded: {classifier.is_loaded}")
        print(f"  - Number of breeds: {len(classifier.breeds)}")
        print(f"  - Input size: {classifier.input_size}")

        return classifier
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        return None


def test_image_processing(image_path):
    """Test image processing"""
    print_header("Testing Image Processing")

    try:
        print(f"Processing image: {image_path}")

        # Validate
        is_valid, error = ImageProcessor.validate_image(image_path)
        print(f"  - Valid: {is_valid}")
        if not is_valid:
            print(f"  - Error: {error}")
            return False

        # Load image
        img = ImageProcessor.load_image(image_path)
        print(f"  - Loaded successfully")

        # Get info
        info = ImageProcessor.get_image_info(img)
        print(f"  - Size: {info['width']}x{info['height']}")
        print(f"  - Mode: {info['mode']}")
        print(f"  - Format: {info['format']}")

        # Prepare for classification
        prepared = ImageProcessor.prepare_for_classification(image_path)
        print(f"  - Prepared for classification")

        print("✓ Image processing successful!")
        return True
    except Exception as e:
        print(f"✗ Error processing image: {e}")
        return False


def test_classification(classifier, image_path):
    """Test classification"""
    print_header("Testing Classification")

    try:
        print(f"Classifying: {image_path}")

        # Get detailed predictions
        results = classifier.predict_detailed(image_path, top_k=5)

        if not results['success']:
            print(f"✗ Classification failed: {results.get('error', 'Unknown error')}")
            return False

        # Print results
        print("\n✓ Classification Results:")
        print(f"\n  Top Prediction:")
        print(f"  - Breed: {results['top_breed']}")
        print(f"  - Confidence: {results['top_confidence']*100:.2f}%")
        print(f"  - Animal Type: {results['animal_type']}")

        print(f"\n  Top 5 Predictions:")
        for i, pred in enumerate(results['predictions'], 1):
            print(f"  {i}. {pred['breed']:<30} {pred['confidence']*100:6.2f}% ({pred['animal_type']})")

        return True
    except Exception as e:
        print(f"✗ Error during classification: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_multiple_formats(classifier):
    """Test different image formats"""
    print_header("Testing Multiple Image Formats")

    # Test with sample images if they exist
    sample_dir = Path("data/sample_images")
    if not sample_dir.exists():
        print("No sample images directory found. Skipping format tests.")
        return

    print(f"Looking for images in: {sample_dir}")

    image_files = list(sample_dir.glob("*.*"))
    supported_files = [
        f for f in image_files
        if f.suffix.lower() in config.SUPPORTED_FORMATS
    ]

    if not supported_files:
        print("No supported image files found in sample_images/")
        return

    print(f"Found {len(supported_files)} supported images\n")

    for img_file in supported_files[:3]:  # Test first 3 images
        print(f"\nTesting: {img_file.name}")
        print("-" * 40)

        # Validate
        is_valid, error = ImageProcessor.validate_image(str(img_file))
        if not is_valid:
            print(f"  ✗ Validation failed: {error}")
            continue

        # Classify
        try:
            results = classifier.predict_detailed(str(img_file), top_k=3)
            if results['success']:
                print(f"  ✓ {results['top_breed']} ({results['top_confidence']*100:.1f}%)")
            else:
                print(f"  ✗ Classification failed")
        except Exception as e:
            print(f"  ✗ Error: {e}")


def run_interactive_test():
    """Run interactive test"""
    print_header("Interactive Classification Test")

    # Load model
    print("Loading model...")
    classifier = test_model_loading()

    if not classifier:
        print("\n✗ Failed to load model. Exiting.")
        return

    print("\n" + "="*60)
    print(" Enter image path to classify (or 'quit' to exit)")
    print("="*60)

    while True:
        try:
            image_path = input("\nImage path: ").strip()

            if image_path.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye!")
                break

            if not image_path:
                continue

            # Remove quotes if present
            image_path = image_path.strip('"\'')

            if not os.path.exists(image_path):
                print(f"✗ File not found: {image_path}")
                continue

            # Test and classify
            if test_image_processing(image_path):
                test_classification(classifier, image_path)

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye!")
            break
        except Exception as e:
            print(f"✗ Error: {e}")


def main():
    """Main test function"""
    print("\n" + "="*60)
    print(" AI Animal Breed Classifier - Test Suite")
    print(f" Version {config.APP_VERSION}")
    print("="*60)

    # Check for command line arguments
    if len(sys.argv) > 1:
        image_path = sys.argv[1]

        print(f"\nTesting with image: {image_path}\n")

        # Load model
        classifier = test_model_loading()
        if not classifier:
            return

        # Test image processing
        if test_image_processing(image_path):
            # Test classification
            test_classification(classifier, image_path)

    else:
        # Run comprehensive tests
        print("\nRunning comprehensive tests...\n")

        # Test 1: Model loading
        classifier = test_model_loading()
        if not classifier:
            print("\n✗ Tests failed at model loading stage.")
            return

        # Test 2: Check for sample images
        sample_dir = Path("data/sample_images")
        if sample_dir.exists() and any(sample_dir.iterdir()):
            test_multiple_formats(classifier)
        else:
            print("\nNo sample images found. Skipping format tests.")
            print("Add images to data/sample_images/ for automatic testing.")

        # Test 3: Interactive mode
        print("\n" + "="*60)
        response = input("\nRun interactive test? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            run_interactive_test()

    print("\n" + "="*60)
    print(" Testing Complete")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
