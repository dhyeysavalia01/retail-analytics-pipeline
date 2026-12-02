# cleaning the CSV file
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "online_retail_II.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "retail_cleaned.csv"

def clean_data(raw_file=None, output_file=None):
    source = Path(raw_file) if raw_file is not None else RAW_FILE
    destination = Path(output_file) if output_file is not None else OUTPUT_FILE
    if not source.is_file():
        raise FileNotFoundError(f"Raw data file not found: {source}")

    print("Reading raw CSV dataset...")

    df = pd.read_csv(source, low_memory=False)

    # removes spaces around text
    df.columns = df.columns.str.strip() 

    # Invoice can contain both numbers and letters (e.g. cancellations)
    for col in ["Invoice", "StockCode", "Customer ID"]:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    # remove duplicate records
    df = df.drop_duplicates()

    # removing missing critical values
    required_columns = [
        "Invoice",
        "StockCode",
        "InvoiceDate",
        "Quantity",
        "Price"
    ]
    df = df.dropna(subset=required_columns)

    # convert numerical columns
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

    # convert date column to datetime
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

    # Remove invalid numerical values and dates
    df = df.dropna(subset=["Quantity", "Price", "InvoiceDate"])

    # keep valid transactions
    df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

    # revenue colums
    df["Revenue"] = df["Quantity"] * df["Price"]

    # year and month cols
    df["Year"] = df["InvoiceDate"].dt.year.astype("int64")
    df["Month"] = df["InvoiceDate"].dt.month.astype("int64")

    # save cleaned data
    destination.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(destination, index=False)

    print("\n✅ Cleaning completed!")
    print("💾 Saved to:", destination)
    return df


if __name__ == "__main__":
    clean_data()
