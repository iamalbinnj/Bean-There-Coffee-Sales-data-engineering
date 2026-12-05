
from pathlib import Path
from src.pipeline import run_pipeline

BASE_DIR = Path(__file__).resolve().parent

RAW_DIRECTORY = BASE_DIR / "data" / "raw"
OUTPUT_DIRECTORY = BASE_DIR / "data" / "processed"
ARCHIVE_DIRECTORY = BASE_DIR / "data" / "archive"


if __name__ == "__main__":
    run_pipeline(
        raw_directory=RAW_DIRECTORY,
        output_directory=OUTPUT_DIRECTORY,
        archive_directory=ARCHIVE_DIRECTORY,
    )
