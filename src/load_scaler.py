import joblib
import pandas as pd
from pathlib import Path

path = Path.cwd().parent / "notebooks" / "scaler.pkl"

def load_iris_scaler():
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")
    return joblib.load(path)