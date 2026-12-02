"""Predict labels for prepared feature rows using a trained baseline model."""
import argparse
import joblib
import pandas as pd

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="model/calvesense_baseline.joblib")
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    bundle = joblib.load(args.model)
    data = pd.read_csv(args.input)
    missing = set(bundle["features"]) - set(data.columns)
    if missing:
        raise ValueError(f"Missing model features: {sorted(missing)}")
    print(bundle["model"].predict(data[bundle["features"]]))

if __name__ == "__main__":
    main()
