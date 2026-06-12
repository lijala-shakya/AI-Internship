# api/config.py
import os
from pathlib import Path

# __file__ is inside api/ folder, so .parent.parent gets us back to the project root
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / 'model'
MODEL_PATH = MODEL_DIR / 'best_model2.pt'
SCALER_PATH = MODEL_DIR / 'scaler.pkl'
METADATA_PATH = MODEL_DIR / 'metadata.json'  # Added to read threshold/input_dim dynamically

# Default fallback threshold
DEFAULT_THRESHOLD = 0.5

# Read the BACKEND_URL for the frontend container, fallback to localhost
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:5000")