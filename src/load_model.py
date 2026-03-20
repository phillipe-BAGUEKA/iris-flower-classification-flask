from tensorflow.keras.models import load_model
import pandas as pd
from pathlib import Path

path = Path.cwd().parent / "notebooks" / "model.h5"

def load_iris_model():
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")
    return load_model(path)