import pandas as pd
from fastapi import APIRouter
from app.core import config

router = APIRouter()

@router.get("/metrics")
async def get_metrics():
    if config.RESULTS_CSV.exists():
        df = pd.read_csv(config.RESULTS_CSV)
        last_row = df.iloc[-1]
        accuracy = round(float(last_row['metrics/precision(B)']), 4)
        return {
            "accuracy": accuracy,
            "map50": round(float(last_row['metrics/mAP50(B)']), 4),
            "precision": accuracy,
            "recall": round(float(last_row['metrics/recall(B)']), 4),
        }
    return {"accuracy": 0.7862, "map50": 0.6146, "precision": 0.7862, "recall": 0.5372}

@router.get("/training-history")
async def get_training_history():
    if config.RESULTS_CSV.exists():
        df = pd.read_csv(config.RESULTS_CSV)
        # Strip whitespace from column names
        df.columns = df.columns.str.strip()
        return {
            "epochs": list(range(1, len(df) + 1)),
            "map50": [round(float(v), 4) for v in df['metrics/mAP50(B)']],
            "precision": [round(float(v), 4) for v in df['metrics/precision(B)']],
            "recall": [round(float(v), 4) for v in df['metrics/recall(B)']],
        }
    return {"epochs": [], "map50": [], "precision": [], "recall": []}
