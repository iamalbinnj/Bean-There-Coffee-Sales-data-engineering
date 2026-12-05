
from pathlib import Path
import shutil

from src.extraction.extract import extract_csv_files
from src.transformation.clean import (
    remove_duplicates,
    standardize_store_names,
    correct_negative_quantities,
    handle_missing_values,
)
from src.validation.validate import validate_dataframe


def run_pipeline(raw_directory, output_directory, archive_directory):
    datasets = extract_csv_files(raw_directory)

    output_directory = Path(output_directory)
    archive_directory = Path(archive_directory)

    output_directory.mkdir(parents=True, exist_ok=True)
    archive_directory.mkdir(parents=True, exist_ok=True)

    for dataset_name, dataset in datasets.items():
        dataframe = dataset["dataframe"]
        raw_file_path = dataset["file_path"]

        print(f"\nProcessing dataset: {dataset_name}")

        dataframe = remove_duplicates(dataframe)
        dataframe = standardize_store_names(dataframe)

        confirmed_ids = dataframe.loc[
            dataframe["quantity"] < 0,
            "transaction_id"
        ].unique().tolist()

        dataframe = correct_negative_quantities(
            dataframe,
            confirmed_ids
        )

        dataframe = handle_missing_values(dataframe)

        if not validate_dataframe(dataframe):
            print(f"Skipping export: {dataset_name}")
            continue

        output_path = output_directory / f"{dataset_name}_cleaned.csv"
        dataframe.to_csv(output_path, index=False)

        print(f"Exported: {output_path}")

        # Preserve the input so the pipeline can be rerun from the same raw data.
        archive_path = archive_directory / raw_file_path.name
        shutil.copy2(str(raw_file_path), str(archive_path))

        print(f"Raw file archived: {archive_path}")
        print("Dataset processing completed.")

    print("\nPipeline finished.")
