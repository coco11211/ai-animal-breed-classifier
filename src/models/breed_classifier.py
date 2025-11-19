"""
AI Model for Animal Breed Classification
Uses pre-trained MobileNetV2 with transfer learning
"""
import os
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.preprocessing import image
import config


class BreedClassifier:
    """Animal breed classifier using deep learning"""

    def __init__(self):
        self.model = None
        self.breeds = config.ALL_BREEDS
        self.input_size = config.MODEL_INPUT_SIZE
        self.is_loaded = False

    def build_model(self):
        """Build the classification model"""
        # Load pre-trained MobileNetV2
        base_model = MobileNetV2(
            input_shape=(*self.input_size, 3),
            include_top=False,
            weights='imagenet',
            pooling='avg'
        )

        # Freeze base model layers
        base_model.trainable = False

        # Build classifier on top
        inputs = keras.Input(shape=(*self.input_size, 3))
        x = base_model(inputs, training=False)
        x = keras.layers.Dropout(0.3)(x)
        x = keras.layers.Dense(512, activation='relu')(x)
        x = keras.layers.Dropout(0.3)(x)
        outputs = keras.layers.Dense(len(self.breeds), activation='softmax')(x)

        self.model = keras.Model(inputs, outputs)
        self.model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        self.is_loaded = True
        return self.model

    def load_model(self):
        """Load pre-trained model or build new one"""
        if os.path.exists(config.MODEL_PATH):
            try:
                self.model = keras.models.load_model(config.MODEL_PATH)
                self.is_loaded = True
                print(f"Model loaded from {config.MODEL_PATH}")
            except Exception as e:
                print(f"Error loading model: {e}")
                print("Building new model...")
                self.build_model()
        else:
            print("No saved model found. Building new model...")
            self.build_model()

    def save_model(self, path=None):
        """Save the model"""
        if self.model is None:
            raise ValueError("No model to save")

        save_path = path or config.MODEL_PATH
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        self.model.save(save_path)
        print(f"Model saved to {save_path}")

    def preprocess_image(self, img):
        """Preprocess image for model input"""
        # Resize image
        if isinstance(img, str):
            img = Image.open(img)

        if img.mode != 'RGB':
            img = img.convert('RGB')

        img = img.resize(self.input_size)

        # Convert to array
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)

        # Preprocess for MobileNetV2
        img_array = preprocess_input(img_array)

        return img_array

    def predict(self, img_path, top_k=5):
        """
        Predict breed from image

        Args:
            img_path: Path to image file or PIL Image
            top_k: Number of top predictions to return

        Returns:
            List of tuples (breed_name, confidence_score)
        """
        if not self.is_loaded:
            self.load_model()

        # Preprocess image
        processed_img = self.preprocess_image(img_path)

        # Make prediction
        predictions = self.model.predict(processed_img, verbose=0)[0]

        # Get top k predictions
        top_indices = np.argsort(predictions)[-top_k:][::-1]

        results = []
        for idx in top_indices:
            breed = self.breeds[idx]
            confidence = float(predictions[idx])
            results.append((breed, confidence))

        return results

    def predict_with_threshold(self, img_path, threshold=None):
        """
        Predict breed with confidence threshold

        Args:
            img_path: Path to image file or PIL Image
            threshold: Minimum confidence threshold

        Returns:
            Tuple of (breed_name, confidence) or (None, 0.0) if below threshold
        """
        threshold = threshold or config.CONFIDENCE_THRESHOLD
        results = self.predict(img_path, top_k=1)

        if results and results[0][1] >= threshold:
            return results[0]
        else:
            return (None, 0.0)

    def get_animal_type(self, breed_name):
        """Determine if breed is dog or cat"""
        if breed_name in config.ANIMAL_BREEDS["dog"]:
            return "dog"
        elif breed_name in config.ANIMAL_BREEDS["cat"]:
            return "cat"
        else:
            return "unknown"

    def predict_detailed(self, img_path, top_k=5):
        """
        Get detailed prediction results

        Args:
            img_path: Path to image file or PIL Image
            top_k: Number of top predictions to return

        Returns:
            Dictionary with detailed results
        """
        predictions = self.predict(img_path, top_k=top_k)

        if not predictions:
            return {
                'success': False,
                'error': 'No predictions available',
                'predictions': []
            }

        top_breed, top_confidence = predictions[0]
        animal_type = self.get_animal_type(top_breed)

        return {
            'success': True,
            'top_breed': top_breed,
            'top_confidence': top_confidence,
            'animal_type': animal_type,
            'predictions': [
                {
                    'breed': breed,
                    'confidence': conf,
                    'animal_type': self.get_animal_type(breed)
                }
                for breed, conf in predictions
            ]
        }


# Global classifier instance
_classifier = None

def get_classifier():
    """Get or create global classifier instance"""
    global _classifier
    if _classifier is None:
        _classifier = BreedClassifier()
        _classifier.load_model()
    return _classifier
