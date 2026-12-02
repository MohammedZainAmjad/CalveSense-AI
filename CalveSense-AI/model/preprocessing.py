"""Sensor preprocessing and window feature extraction."""
import numpy as np
import pandas as pd

SENSOR_COLUMNS = ["ax_g", "ay_g", "az_g", "gx_dps", "gy_dps", "gz_dps"]

def load_sensor_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = set(SENSOR_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing sensor columns: {sorted(missing)}")
    return df.dropna(subset=SENSOR_COLUMNS).reset_index(drop=True)

def extract_window_features(window: pd.DataFrame) -> dict:
    features = {}
    for col in SENSOR_COLUMNS:
        values = window[col].astype(float).to_numpy()
        features[f"{col}_mean"] = float(np.mean(values))
        features[f"{col}_std"] = float(np.std(values))
        features[f"{col}_min"] = float(np.min(values))
        features[f"{col}_max"] = float(np.max(values))
        features[f"{col}_range"] = float(np.ptp(values))
        features[f"{col}_rms"] = float(np.sqrt(np.mean(values ** 2)))
    return features

def make_windows(df: pd.DataFrame, window_size: int = 100, step: int = 50):
    if window_size <= 0 or step <= 0:
        raise ValueError("window_size and step must be positive")
    for start in range(0, max(0, len(df) - window_size + 1), step):
        yield start, extract_window_features(df.iloc[start:start + window_size])
