
import logging
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "logs" / "pipeline.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    filename=LOG_FILE,
    filemode="a",
    format="%(asctime)s | %(levelname)s | %(message)s",
    force=True
)

try:
    from .extract import extract_data
    from .clean import clean_data
    from .transform import transform_data
    from .load import load_data

except ImportError:
    from extract import extract_data
    from clean import clean_data
    from transform import transform_data
    from load import load_data


def execute_stage(stage_name, function, *args, **kwargs):
    """Execute an ETL stage and record its execution time."""

    start_time = time.time()

    logging.info("Started: %s", stage_name)

    result = function(*args, **kwargs)

    elapsed = time.time() - start_time

    logging.info(
        "✅ Completed: %s | elapsed=%.2fs",
        stage_name,
        elapsed
    )

    return result


def run_pipeline():

    pipeline_start = time.time()

    try:
        logging.info("=" * 50)
        logging.info("🟢 PIPELINE STARTED")

        execute_stage("Extraction", extract_data)
        execute_stage("Cleaning", clean_data)
        execute_stage("Transformation", transform_data)

        loaded_rows, load_elapsed = execute_stage(
            "Database Loading",
            load_data,
            if_exists="append" # replace (when testing)
        )

        total_elapsed = time.time() - pipeline_start

        logging.info(
            "✅ PIPELINE COMPLETED | loaded_rows=%d | total_time=%.2fs",
            loaded_rows,
            total_elapsed
        )

        print(f"Pipeline completed successfully!")
        print(f"Rows loaded: {loaded_rows}")
        print(f"Total execution time: {total_elapsed:.2f} seconds")

        return loaded_rows

    except Exception:
        logging.exception("PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()
