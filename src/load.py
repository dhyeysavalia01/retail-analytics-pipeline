import os
import time
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


BASE_DIR = Path(__file__).resolve().parent.parent
PARQUET_DIR = BASE_DIR / "data" / "parquet"


def load_data(parquet_dir=None, env_file=None, if_exists="append"):
    """Read partitioned Parquet data and load it into MySQL."""
    source = Path(parquet_dir) if parquet_dir is not None else PARQUET_DIR
    environment = Path(env_file) if env_file is not None else BASE_DIR / ".env"
    if not source.is_dir():
        raise FileNotFoundError(f"Parquet data directory not found: {source}")

    load_dotenv(environment)
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_name = os.getenv("DB_NAME")

    credentials = [db_host, db_port, db_user, db_password, db_name]
    if not all(credentials):
        raise ValueError("Missing DB credentials in .env file")

    connection_string = (
        f"mysql+pymysql://{quote_plus(db_user)}:"
        f"{quote_plus(db_password)}@"
        f"{db_host}:{db_port}/{db_name}"
    )
    engine = create_engine(connection_string)

    df = pd.read_parquet(source)
    df.rename(columns={"Customer ID": "Customer_ID"}, inplace=True)

    start_time = time.time()
    try:
        df.to_sql(
            name="retail_sales",
            con=engine,
            if_exists=if_exists,
            index=False,
            chunksize=1000,
            method="multi"
        )
    finally:
        engine.dispose()

    elapsed_time = time.time() - start_time
    print("✅ Data successfully loaded into MySQL!")
    print("⏳ time elapsed(sec): ", elapsed_time)
    return len(df), elapsed_time


if __name__ == "__main__":
    load_data()
