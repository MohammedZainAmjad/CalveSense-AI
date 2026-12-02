"""Train a baseline classifier from prepared labelled feature data."""
import argparse
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GroupShuffleSplit

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Prepared feature CSV")
    parser.add_argument("--output", default="model/calvesense_baseline.joblib")
    args = parser.parse_args()
    df = pd.read_csv(args.input)
    if "label" not in df.columns:
        raise ValueError("Input must contain a researcher/veterinarian-assigned label.")
    if "cow_id" not in df.columns:
        raise ValueError("Input must contain cow_id for animal-wise holdout.")
    drop_cols = {"label", "cow_id", "timestamp", "event_time"}
    features = [c for c in df.columns if c not in drop_cols]
    X, y, groups = df[features], df["label"], df["cow_id"]
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
    train_idx, test_idx = next(splitter.split(X, y, groups))
    model = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42)
    model.fit(X.iloc[train_idx], y.iloc[train_idx])
    print(classification_report(y.iloc[test_idx], model.predict(X.iloc[test_idx]), zero_division=0))
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "features": features}, args.output)
    print(f"Saved baseline model to {args.output}")

if __name__ == "__main__":
    main()
