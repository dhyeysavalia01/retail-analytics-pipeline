from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "online_retail_II.csv"


def extract_data(raw_file=None):
    """Read the source retail CSV and return it as a DataFrame."""
    source = Path(raw_file) if raw_file is not None else RAW_FILE
    if not source.is_file():
        raise FileNotFoundError(f"Raw data file not found: {source}")

    print(f"Reading raw data: {source}")
    return pd.read_csv(source, low_memory=False)


if __name__ == "__main__":
    extract_data()