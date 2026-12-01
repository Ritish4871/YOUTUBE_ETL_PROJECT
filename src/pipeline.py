"""Run the complete MediaPulse extract-transform-validate-load pipeline."""
import argparse
from pathlib import Path
import pandas as pd

try:  # Supports both `python src/pipeline.py` and `python -m src.pipeline`.
    from .extract import extract_csv
    from .transform import transform_data
    from .validate import validate_data
    from .load import load_to_sqlite
    from .analyze import create_reports
except ImportError:  # Direct script execution from the project root.
    from extract import extract_csv
    from transform import transform_data
    from validate import validate_data
    from load import load_to_sqlite
    from analyze import create_reports

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_project_path(path_text: str) -> Path:
    """Resolve a command-line path relative to the project root if needed."""
    path = Path(path_text)
    return path if path.is_absolute() else PROJECT_ROOT / path


def run_pipeline(input_path: Path, database_path: Path) -> dict[str, int]:
    """Execute all ETL stages and return a small run summary."""
    print("[1/5] Extracting source CSV...")
    raw_data = extract_csv(input_path)
    print(f"      Extracted {len(raw_data)} raw row(s).")

    print("[2/5] Transforming and standardizing data...")
    transformed_data = transform_data(raw_data)

    print("[3/5] Validating records...")
    valid_data, rejected_data = validate_data(transformed_data)
    processed_directory = PROJECT_ROOT / "data" / "processed"
    rejected_directory = PROJECT_ROOT / "data" / "rejected"
    processed_directory.mkdir(parents=True, exist_ok=True)
    rejected_directory.mkdir(parents=True, exist_ok=True)
    valid_data.to_csv(processed_directory / "clean_media_metrics.csv", index=False)
    rejected_data.to_csv(rejected_directory / "rejected_records.csv", index=False)
    print(f"      Accepted {len(valid_data)} row(s); rejected {len(rejected_data)} row(s).")

    if valid_data.empty:
        raise ValueError("No valid records remain after validation. Check the rejected-records CSV.")

    print("[4/5] Loading records into SQLite...")
    loaded_rows = load_to_sqlite(valid_data, database_path)
    print(f"      Processed {loaded_rows} valid row(s) into {database_path}.")

    print("[5/5] Creating SQL reports...")
    report_counts = create_reports(database_path, PROJECT_ROOT / "outputs")
    for report_name, row_count in report_counts.items():
        print(f"      {report_name}.csv: {row_count} row(s)")

    return {
        "raw_rows": len(raw_data),
        "accepted_rows": len(valid_data),
        "rejected_rows": len(rejected_data),
        "loaded_rows": loaded_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the MediaPulse media metrics ETL pipeline.")
    parser.add_argument(
        "--input",
        default="data/raw/media_metrics.csv",
        help="Input CSV path (relative to the project folder or absolute).",
    )
    parser.add_argument(
        "--database",
        default="outputs/mediapulse.db",
        help="SQLite database path (relative to the project folder or absolute).",
    )
    args = parser.parse_args()

    input_path = resolve_project_path(args.input)
    database_path = resolve_project_path(args.database)
    summary = run_pipeline(input_path, database_path)

    print("\nPipeline completed successfully.")
    print(
        "Summary: "
        f"{summary['raw_rows']} raw, "
        f"{summary['accepted_rows']} accepted, "
        f"{summary['rejected_rows']} rejected."
    )


if __name__ == "__main__":
    main()
