import pandas as pd
from pathlib import Path

path = Path.cwd().parent / "data" / "iris.csv"

def load_data() -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")
    return pd.read_csv(path)