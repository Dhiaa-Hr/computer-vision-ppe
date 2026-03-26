import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
STATIC_DIR = BASE_DIR / "frontend_html" / "static"
TEMPLATES_DIR = BASE_DIR / "frontend_html" / "templates"
UPLOAD_DIR = STATIC_DIR / "uploads"
PROCESSED_DIR = STATIC_DIR / "processed"
MODEL_PATH = BASE_DIR / "ppe_results" / "ppe_run" / "weights" / "best.pt"
RESULTS_CSV = BASE_DIR / "ppe_results" / "ppe_run" / "results.csv"

# Class Categories
SAFE_CLASSES = ["Hardhat", "Safety Vest", "Mask", "Goggles", "Boots", "Gloves"]
VIOLATION_CLASSES = ["NO-Hardhat", "NO-Safety Vest", "NO-Mask", "NO-Goggles", "NO-Boots", "NO-Gloves"]
NEUTRAL_CLASSES = ["Person", "Vehicle", "Machinery", "Safety Cone", "machinery", "vehicle"]

# Ensure directories
for d in [UPLOAD_DIR, PROCESSED_DIR]:
    d.mkdir(parents=True, exist_ok=True)
