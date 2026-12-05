
from pathlib import Path
import pandas as pd


def extract_csv_files(raw_directory):
    raw_directory = Path(raw_directory)
    csv_files = list(raw_directory.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {raw_directory}"
        )

    datasets = {}

    for file_path in csv_files:
        dataframe = pd.read_csv(file_path)
        datasets[file_path.stem] = {
            "dataframe": dataframe,
            "file_path": file_path
        }

        print(f"Extracted: {file_path.name}")
        print(f"Records: {len(dataframe)}")
        print(f"Columns: {len(dataframe.columns)}")
        print("-" * 40)

    return datasets
