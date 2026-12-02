import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "retail_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "data" / "parquet"


def transform_data(input_file=None, output_dir=None):
    source = Path(input_file) if input_file is not None else INPUT_FILE
    destination = Path(output_dir) if output_dir is not None else OUTPUT_DIR
    if not source.is_file():
        raise FileNotFoundError(f"Cleaned data file not found: {source}")

    print("Reading cleaned CSV...")
    df = pd.read_csv(
        source,
        dtype={
            "Invoice": "string",
            "StockCode": "string",
            "Customer ID": "string"
        },
        low_memory=False,
        parse_dates=["InvoiceDate"]
    )

    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="raise")
    df["Price"] = pd.to_numeric(df["Price"], errors="raise")
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="raise")
    df["Year"] = df["Year"].astype("int64")
    df["Month"] = df["Month"].astype("int64")

    print("Data types validated:")
    print(df.dtypes)
    print("\nConverting CSV to partitioned Parquet...")

    destination.mkdir(parents=True, exist_ok=True)
    df.to_parquet(
        destination,
        engine="pyarrow",
        partition_cols=["Year", "Month"],
        index=False
    )

    print("Parquet conversion successful!")
    print("Total records:", len(df))
    print("Output directory:", destination)
    return df


if __name__ == "__main__":
    transform_data()
