"""
Configuration settings for AI Animal Breed Classifier
"""
import os

# Application Settings
APP_NAME = "AI Animal Breed Classifier"
APP_VERSION = "1.0.0"
APP_AUTHOR = "AI Classifier Team"

# Window Settings
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
WINDOW_MIN_WIDTH = 800
WINDOW_MIN_HEIGHT = 600

# Model Settings
MODEL_PATH = os.path.join("src", "models", "breed_classifier_model.h5")
MODEL_INPUT_SIZE = (224, 224)
CONFIDENCE_THRESHOLD = 0.3

# Supported animal types and breeds
ANIMAL_BREEDS = {
    "dog": [
        "Labrador Retriever", "German Shepherd", "Golden Retriever", "French Bulldog",
        "Bulldog", "Poodle", "Beagle", "Rottweiler", "Yorkshire Terrier", "Boxer",
        "Dachshund", "Siberian Husky", "Great Dane", "Doberman Pinscher", "Australian Shepherd",
        "Miniature Schnauzer", "Cavalier King Charles Spaniel", "Shih Tzu", "Boston Terrier",
        "Pomeranian", "Havanese", "Shetland Sheepdog", "Brittany", "Pembroke Welsh Corgi",
        "Australian Cattle Dog", "Cocker Spaniel", "Miniature Pinscher", "Chihuahua",
        "English Springer Spaniel", "Border Collie", "Mastiff", "Basset Hound", "Pug",
        "Shiba Inu", "Akita", "Bullmastiff", "Newfoundland", "Bloodhound", "Bernese Mountain Dog",
        "Saint Bernard", "Weimaraner", "Vizsla", "Rhodesian Ridgeback", "Dalmatian",
        "Alaskan Malamute", "Samoyed", "Chow Chow", "Collie", "West Highland White Terrier",
        "Jack Russell Terrier", "Scottish Terrier", "Bull Terrier", "Staffordshire Bull Terrier",
        "American Staffordshire Terrier", "Airedale Terrier", "Cairn Terrier", "Irish Setter",
        "English Setter", "Gordon Setter", "Pointer", "Whippet", "Greyhound", "Italian Greyhound",
        "Afghan Hound", "Saluki", "Irish Wolfhound", "Great Pyrenees", "Anatolian Shepherd",
        "Cane Corso", "Belgian Malinois", "Belgian Tervuren", "Old English Sheepdog",
        "Bichon Frise", "Maltese", "Papillon", "Pekingese", "Lhasa Apso", "Japanese Chin",
        "Chinese Crested", "Basenji", "Finnish Spitz", "Norwegian Elkhound", "Keeshond",
        "Schipperke", "Tibetan Terrier", "Tibetan Spaniel", "Shih Tzu", "American Eskimo Dog",
        "Coton de Tulear", "Lowchen", "Xoloitzcuintli", "Pharaoh Hound", "Ibizan Hound",
        "Norwegian Lundehund", "Canaan Dog", "Sloughi", "Azawakh", "Bergamasco", "Komondor",
        "Puli", "Bouvier des Flandres", "Black Russian Terrier", "Giant Schnauzer",
        "Standard Schnauzer", "Portuguese Water Dog", "Spanish Water Dog", "Irish Water Spaniel",
        "American Water Spaniel", "Curly-Coated Retriever", "Flat-Coated Retriever",
        "Nova Scotia Duck Tolling Retriever", "Chesapeake Bay Retriever", "Clumber Spaniel",
        "Sussex Spaniel", "Field Spaniel", "Welsh Springer Spaniel", "English Cocker Spaniel",
        "German Shorthaired Pointer", "German Wirehaired Pointer", "Wirehaired Pointing Griffon"
    ],
    "cat": [
        "Abyssinian", "American Shorthair", "Bengal", "Birman", "Bombay",
        "British Shorthair", "Burmese", "Chartreux", "Devon Rex", "Egyptian Mau",
        "Exotic Shorthair", "Himalayan", "Maine Coon", "Manx", "Norwegian Forest Cat",
        "Oriental", "Persian", "Ragdoll", "Russian Blue", "Scottish Fold",
        "Siamese", "Siberian", "Sphynx", "Tonkinese", "Turkish Angora"
    ]
}

# Get all breeds as a flat list
ALL_BREEDS = ANIMAL_BREEDS["dog"] + ANIMAL_BREEDS["cat"]

# UI Theme
THEME_COLOR = "#0078D4"  # Windows 11 Blue
THEME_COLOR_DARK = "#005A9E"
BACKGROUND_COLOR = "#F3F3F3"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#1F1F1F"
SUCCESS_COLOR = "#107C10"
ERROR_COLOR = "#D13438"
WARNING_COLOR = "#FF8C00"

# Image Settings
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10MB
SUPPORTED_FORMATS = [".jpg", ".jpeg", ".png", ".bmp", ".webp"]

# Cache Settings
CACHE_DIR = os.path.join("data", "cache")
TEMP_DIR = os.path.join("data", "temp")

# Create necessary directories
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
