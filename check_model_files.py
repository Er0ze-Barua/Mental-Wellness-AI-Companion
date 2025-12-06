# check_model_files.py

import os
from pathlib import Path

# Get the path to the models directory
# This assumes the script is in the main project folder
MODELS_DIR = Path(__file__).resolve().parent / "models"

DISTILBERT_PATH = MODELS_DIR / "distilbert_final_model"
MENTALBERT_PATH = MODELS_DIR / "mentalbert_final_model"

print("--- Checking files for MentalBERT ---")
try:
    mentalbert_files = os.listdir(MENTALBERT_PATH)
    print(f"Path: {MENTALBERT_PATH}")
    print("Files found:", mentalbert_files)
except FileNotFoundError:
    print(f"ERROR: mentalbert_final_model folder not found at {MENTALBERT_PATH}!")
    print("Please double-check the folder name.")

print("\n--- Checking files for DistilBERT ---")
try:
    distilbert_files = os.listdir(DISTILBERT_PATH)
    print(f"Path: {DISTILBERT_PATH}")
    print("Files found:", distilbert_files)
except FileNotFoundError:
    print(f"ERROR: distilbert_final_model folder not found at {DISTILBERT_PATH}!")
    print("Please double-check the folder name.")